import json
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = REPO_ROOT / "data"

MD_PATH = DATA_DIR / "human_responses.md"
DOCX_PATH = DATA_DIR / "benchmark_questions.txt"
OUT_PATH = DATA_DIR / "benchmark_25.json"


def parse_from_markdown(text: str) -> list[dict]:
    # Matches numbered items: 1. **Question text** followed by answer paragraphs
    pattern = re.compile(
        r"(?m)^(\d{1,2})\.\s+\*\*(.+?)\*\*\s*\n(.*?)(?=^\d{1,2}\.\s+\*\*|\Z)",
        re.DOTALL,
    )
    items = []
    for match in pattern.finditer(text):
        q_id = int(match.group(1))
        question = re.sub(r"\s+", " ", match.group(2)).strip()
        answer = re.sub(r"\n{3,}", "\n\n", match.group(3)).strip()
        answer = answer.replace(r"\-", "-").replace(r"\_", "_")
        items.append(
            {
                "id": q_id,
                "question": question,
                "human_reference": answer,
            }
        )
    return items


def parse_from_docx(docx_path: Path) -> list[dict]:
    from docx import Document

    doc = Document(str(docx_path))
    items = []
    current_q = None
    answer_lines: list[str] = []

    q_header_re = re.compile(r"^(\d{1,2})\.\s+(.+)$")

    for para in doc.paragraphs:
        raw = para.text.strip()
        if not raw:
            continue
        is_bold_start = bool(para.runs and para.runs[0].bold)
        m = q_header_re.match(raw)
        if m and (is_bold_start or raw.endswith("?")):
            if current_q is not None:
                items.append(
                    {
                        "id": current_q[0],
                        "question": current_q[1],
                        "human_reference": "\n\n".join(answer_lines).strip(),
                    }
                )
            current_q = (int(m.group(1)), m.group(2).strip())
            answer_lines = []
        elif current_q is not None:
            answer_lines.append(raw)

    if current_q is not None:
        items.append(
            {
                "id": current_q[0],
                "question": current_q[1],
                "human_reference": "\n\n".join(answer_lines).strip(),
            }
        )
    return items


def main() -> None:
    if MD_PATH.exists():
        items = parse_from_markdown(MD_PATH.read_text(encoding="utf-8"))
        source = str(MD_PATH)
    elif DOCX_PATH.exists():
        items = parse_from_docx(DOCX_PATH)
        source = str(DOCX_PATH)
    else:
        raise FileNotFoundError(
            f"Neither '{MD_PATH}' nor '{DOCX_PATH}' was found."
        )

    assert len(items) == 25, f"Expected 25 questions from {source}, got {len(items)}."
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(items, indent=2), encoding="utf-8")
    print(f"Saved 25 benchmark questions from {source} -> {OUT_PATH}")


if __name__ == "__main__":
    main()