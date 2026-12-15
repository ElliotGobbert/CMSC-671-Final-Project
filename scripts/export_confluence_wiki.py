import json
import os
import re
import time
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup
from markdownify import markdownify as md

BASE_URL = "https://umbc.atlassian.net"
ROOT_PAGE_ID = "1082589207"  # UMBC HPCF - chip
REPO_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = REPO_ROOT / "data" / "wiki_markdown_export"


def make_session() -> requests.Session:
    session = requests.Session()
    # Confluence Cloud requires a User-Agent header to render macros in export_view
    session.headers.update(
        {
            "Accept": "application/json",
            "User-Agent": "chipRAG-wiki-exporter/1.0",
        }
    )
    email = os.getenv("CONFLUENCE_EMAIL")
    token = os.getenv("CONFLUENCE_API_TOKEN")
    if email and token:
        session.auth = (email, token)
    return session


def slugify(text: str, max_len: int = 80) -> str:
    text = re.sub(r"[^\w\s-]", "", text).strip()
    text = re.sub(r"[-\s]+", "_", text)
    return (text or "untitled")[:max_len]


def get_page(session: requests.Session, page_id: str) -> dict:
    url = f"{BASE_URL}/wiki/api/v2/pages/{page_id}"
    resp = session.get(url, params={"body-format": "export_view"}, timeout=30)
    resp.raise_for_status()
    return resp.json()


def get_child_pages(session: requests.Session, page_id: str) -> list[dict]:
    url = f"{BASE_URL}/wiki/api/v2/pages/{page_id}/children"
    params = {"limit": 100}
    children = []

    while url:
        resp = session.get(url, params=params, timeout=30)
        resp.raise_for_status()
        payload = resp.json()
        for item in payload.get("results", []):
            if item.get("type", "page") == "page" and item.get("status", "current") == "current":
                children.append(item)

        next_rel = payload.get("_links", {}).get("next")
        url = urljoin(BASE_URL, next_rel) if next_rel else None
        params = None  # cursor is already embedded in _links.next

    return children


def detect_code_language(el) -> str:
    params = el.get("data-syntaxhighlighter-params", "")
    match = re.search(r"brush:\s*([a-zA-Z0-9_-]+)", params)
    if match:
        brush = match.group(1).lower()
        return "bash" if brush in {"shell", "sh", "bash", "console"} else brush
    code = el.find("code")
    if code and code.get("class"):
        for cls in code["class"]:
            if cls.startswith("language-"):
                return cls.removeprefix("language-")
    return ""


def html_to_clean_markdown(html: str) -> str:
    if not html:
        return ""

    soup = BeautifulSoup(html, "html.parser")

    # Strip non-content UI chrome
    for tag in soup(["script", "style"]):
        tag.decompose()
    for chrome in soup.select(".expand-control, .copy-clipboard-button, .aui-icon"):
        chrome.decompose()

    # Preserve Confluence info/warning/note callout boxes as blockquotes
    for macro in soup.select("div.confluence-information-macro"):
        macro_type = "Note"
        for cls in macro.get("class", []):
            if "warning" in cls:
                macro_type = "Warning"
            elif "tip" in cls:
                macro_type = "Tip"
            elif "info" in cls:
                macro_type = "Info"
        body = macro.select_one(".confluence-information-macro-body")
        if body:
            bq = soup.new_tag("blockquote")
            label = soup.new_tag("strong")
            label.string = f"{macro_type}: "
            bq.append(label)
            for child in list(body.contents):
                bq.append(child)
            macro.replace_with(bq)

    markdown = md(
        str(soup),
        heading_style="ATX",
        bullets="-",
        code_language_callback=detect_code_language,
    )
    markdown = re.sub(r"\n{3,}", "\n\n", markdown)
    return markdown.strip()


def crawl_tree(
    session: requests.Session,
    page_id: str,
    breadcrumb: list[str],
    dir_path: Path,
    manifest: list[dict],
) -> None:
    page = get_page(session, page_id)
    title = page.get("title", f"Page_{page_id}").strip()
    current_crumbs = breadcrumb + [title]
    breadcrumb_str = " > ".join(current_crumbs)

    version = page.get("version", {})
    updated_at = version.get("createdAt", "")
    version_num = version.get("number", "")
    webui = page.get("_links", {}).get("webui", "")
    page_url = urljoin(f"{BASE_URL}/wiki/", webui.lstrip("/")) if webui else ""

    raw_html = page.get("body", {}).get("export_view", {}).get("value", "")
    markdown_body = html_to_clean_markdown(raw_html)

    children = get_child_pages(session, page_id)

    # If a page has children, put it in its own folder as index.md; otherwise <slug>.md
    slug = slugify(title)
    if children:
        page_dir = dir_path / slug
        page_dir.mkdir(parents=True, exist_ok=True)
        out_file = page_dir / "index.md"
    else:
        dir_path.mkdir(parents=True, exist_ok=True)
        page_dir = dir_path
        out_file = dir_path / f"{slug}.md"

    front_matter = (
        "---\n"
        f'page_id: "{page_id}"\n'
        f"title: {json.dumps(title)}\n"
        f"breadcrumb: {json.dumps(breadcrumb_str)}\n"
        f'updated_at: "{updated_at}"\n'
        f"version: {version_num}\n"
        f'url: "{page_url}"\n'
        "---\n\n"
    )

    out_file.write_text(
        f"{front_matter}# {title}\n\n{markdown_body}\n",
        encoding="utf-8",
    )

    rel_path = str(out_file.relative_to(OUT_DIR))
    manifest.append(
        {
            "page_id": page_id,
            "title": title,
            "breadcrumb": breadcrumb_str,
            "updated_at": updated_at,
            "version": version_num,
            "char_count": len(markdown_body),
            "file": rel_path,
        }
    )
    print(f"[{len(manifest):03d}] {breadcrumb_str} ({len(markdown_body)} chars)")

    time.sleep(0.15)  # polite rate-limiting

    for child in children:
        crawl_tree(
            session=session,
            page_id=str(child["id"]),
            breadcrumb=current_crumbs,
            dir_path=page_dir,
            manifest=manifest,
        )


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    session = make_session()
    manifest: list[dict] = []

    try:
        crawl_tree(
            session=session,
            page_id=ROOT_PAGE_ID,
            breadcrumb=[],
            dir_path=OUT_DIR,
            manifest=manifest,
        )
    except requests.HTTPError as exc:
        status = exc.response.status_code if exc.response is not None else "?"
        print(f"\nHTTP {status} error: {exc}")
        if status in (401, 403):
            print(
                "Anonymous API access returned 401/403. Set credentials and retry:\n"
                '  export CONFLUENCE_EMAIL="you@umbc.edu"\n'
                '  export CONFLUENCE_API_TOKEN="your_atlassian_api_token"'
            )
        raise

    manifest_path = OUT_DIR / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"\nExported {len(manifest)} pages to {OUT_DIR}/ (manifest saved to {manifest_path}).")


if __name__ == "__main__":
    main()