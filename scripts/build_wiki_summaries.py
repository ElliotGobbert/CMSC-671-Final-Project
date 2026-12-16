import argparse
import gc
import json
import re
from pathlib import Path

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_WIKI_DIR = REPO_ROOT / "data" / "wiki_markdown_export"
DEFAULT_OUT_PATH = REPO_ROOT / "data" / "processed" / "wiki_summaries.json"
DEFAULT_MODEL = "Qwen/Qwen2.5-32B-Instruct"

SUMMARY_SYSTEM_PROMPT = """You are an HPC technical writer indexing UMBC chip cluster documentation for semantic search.
Summarize the given Confluence wiki page into ONE dense, factual paragraph (100 to 160 words).
Requirements:
- State what problems or user questions this page answers.
- Explicitly preserve key Slurm commands, flags (e.g., --gres, --partition, --qos), cluster names (chip-cpu, chip-gpu), filesystem paths, quotas, and software/module names mentioned on the page.
- Do NOT include Markdown headers, bullet lists, or meta-commentary like "This page discusses...". Write plain prose only."""


def parse_markdown_file(md_path: Path) -> tuple[dict, str]:
    raw = md_path.read_text(encoding="utf-8")
    meta: dict = {}
    body = raw
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", raw, re.DOTALL)
    if m:
        fm_block, body = m.group(1), m.group(2)
        for line in fm_block.splitlines():
            if ":" not in line:
                continue
            key, val = line.split(":", 1)
            key = key.strip()
            val = val.strip()
            try:
                meta[key] = json.loads(val)
            except json.JSONDecodeError:
                meta[key] = val.strip("\"'")
    return meta, body.strip()


def load_summarizer(model_id: str):
    print(f"Loading 4-bit summarizer model: {model_id} ...", flush=True)
    bnb_config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_compute_dtype=torch.bfloat16,
        bnb_4bit_use_double_quant=True,
    )
    tokenizer = AutoTokenizer.from_pretrained(model_id)
    model = AutoModelForCausalLM.from_pretrained(
        model_id,
        quantization_config=bnb_config,
        device_map="auto",
    )
    model.eval()
    return model, tokenizer


def summarize_page(model, tokenizer, title: str, breadcrumb: str, body: str) -> str:
    clipped_body = body[:16000]
    user_msg = (
        f"Page Title: {title}\n"
        f"Hierarchy: {breadcrumb}\n\n"
        f"Page Content:\n{clipped_body}\n\n"
        "Write the dense search summary (100-160 words):"
    )
    messages = [
        {"role": "system", "content": SUMMARY_SYSTEM_PROMPT},
        {"role": "user", "content": user_msg},
    ]
    inputs = tokenizer.apply_chat_template(
        messages,
        tokenize=True,
        add_generation_prompt=True,
        return_tensors="pt",
        return_dict=True,
    ).to(model.device)

    pad_id = tokenizer.pad_token_id if tokenizer.pad_token_id is not None else tokenizer.eos_token_id
    with torch.inference_mode():
        out = model.generate(
            **inputs,
            max_new_tokens=260,
            do_sample=False,
            eos_token_id=tokenizer.eos_token_id,
            pad_token_id=pad_id,
        )
    gen_tokens = out[0][inputs["input_ids"].shape[-1]:]
    summary = tokenizer.decode(gen_tokens, skip_special_tokens=True).strip()
    return re.sub(r"\s+", " ", summary)


def main() -> None:
    parser = argparse.ArgumentParser(description="Build dense offline summaries for Confluence Markdown pages.")
    parser.add_argument("--wiki-dir", type=Path, default=DEFAULT_WIKI_DIR)
    parser.add_argument("--out-path", type=Path, default=DEFAULT_OUT_PATH)
    parser.add_argument("--model", type=str, default=DEFAULT_MODEL)
    parser.add_argument("--force", action="store_true", help="Rebuild summaries even if out-path already exists.")
    args = parser.parse_args()

    if args.out_path.exists() and not args.force:
        print(f"Summaries already exist at {args.out_path}. Pass --force to regenerate.", flush=True)
        return

    manifest_path = args.wiki_dir / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    print(f"Loaded {len(manifest)} pages from {manifest_path}", flush=True)

    model, tokenizer = load_summarizer(args.model)
    records = []

    for idx, entry in enumerate(manifest, start=1):
        doc_id = f"DOC_{idx:02d}"
        md_path = args.wiki_dir / entry["file"]
        meta, body = parse_markdown_file(md_path)

        title = meta.get("title") or entry["title"]
        breadcrumb = meta.get("breadcrumb") or entry["breadcrumb"]
        url = meta.get("url", "")
        page_id = str(meta.get("page_id") or entry["page_id"])

        # Very short pages (<600 chars) are already summary-length; summarize everything else
        if len(body) < 600:
            summary = re.sub(r"\s+", " ", body).strip()
        else:
            summary = summarize_page(model, tokenizer, title, breadcrumb, body)

        records.append(
            {
                "doc_id": doc_id,
                "page_id": page_id,
                "title": title,
                "breadcrumb": breadcrumb,
                "url": url,
                "file": entry["file"],
                "char_count": len(body),
                "summary": summary,
            }
        )
        print(f"  [{doc_id}/{len(manifest):02d}] {title} ({len(summary)} chars)", flush=True)

    args.out_path.parent.mkdir(parents=True, exist_ok=True)
    args.out_path.write_text(json.dumps(records, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nSaved {len(records)} wiki summaries -> {args.out_path}", flush=True)

    del model, tokenizer
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main()