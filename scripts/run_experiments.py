import argparse
import gc
import json
import re
import time
from pathlib import Path

import faiss
import numpy as np
import pandas as pd
import torch
from sentence_transformers import SentenceTransformer
from transformers import AutoModelForCausalLM, AutoTokenizer

REPO_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = REPO_ROOT / "data"

MODELS = {
    "qwen": "Qwen/Qwen2.5-3B-Instruct",
    "mistral": "mistralai/Mistral-7B-Instruct-v0.3",
}

VARIANTS = ["md_fixed", "md_structured", "md_semantic", "summary_links"]
CONDITIONS = ["wiki", "rt_wiki"]

EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
TOP_K = 3
RT_CHUNK_CHARS = 1500
FIXED_CHUNK_CHARS = 1200
FIXED_CHUNK_OVERLAP = 200
STRUCTURED_MAX_CHARS = 1000  # ~220-250 tokens, fits inside MiniLM's 256-token ceiling
SEMANTIC_MIN_CHARS = 250
SEMANTIC_MAX_CHARS = 1000
MAX_NEW_TOKENS = 768
SUMMARY_MAX_NEW_TOKENS = 384

# Identical to run_baseline.py so md_fixed / md_structured / md_semantic isolate chunking cleanly
BASE_SYSTEM_PROMPT = """You are a support assistant for the UMBC chip HPC cluster.
Use only the retrieved institutional evidence for site-specific facts.
Do not invent commands, paths, partitions, accounts, policies, or system details.
Give safe, step-by-step instructions when the evidence supports them.
If the evidence is insufficient, clearly state what information is missing.
Provide a detailed answer with at least 5 numbered steps.
Explain each step clearly in 2-3 sentences.
Always complete your response fully. Do not stop mid-sentence."""

# Concise sysadmin pointer prompt for summary_links mode
SYSADMIN_LINK_SYSTEM_PROMPT = """You are a senior HPC systems administrator supporting users on the UMBC chip cluster.
Answer concisely and directly like a real sysadmin (3 to 6 sentences or brief bullet points).
Do NOT regurgitate long multi-step tutorials or invent commands, flags, paths, partitions, or policies.
Whenever a retrieved Wiki page covers the procedure, configuration, or policy needed, reference it inline using its exact tag format [[LINK:DOC_XX]] (for example: "See [[LINK:DOC_12]] for partition and QOS rules.").
Use ONLY DOC_XX tags that appear in the retrieved evidence.
If the retrieved evidence is insufficient or the user's question is missing key details (like job script, error log, or environment), briefly ask the clarifying question or direct them to submit a help ticket."""

FALLBACK_MESSAGE = (
    "I could not find enough reliable information in the chip RT ticket "
    "and Wiki knowledge base to answer this question safely. "
    "Please submit a chip/HPC help ticket so the support team can assist you."
)

EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
PHONE_RE = re.compile(r"\b(?:\+?1[-.\s]?)?(?:\(?\d{3}\)?[-.\s]?)\d{3}[-.\s]?\d{4}\b")
IP_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
USERPATH_RE = re.compile(r"/(?:users|home|nfs/users)/[^/\s]+")
LINK_TAG_RE = re.compile(r"\[\[LINK:(DOC_\d+)\]\]")


def normalize_text(text: str) -> str:
    if not isinstance(text, str):
        return ""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"[ \t]{2,}", " ", text)
    return text.strip()


def anonymize_text(text: str) -> str:
    text = normalize_text(text)
    text = EMAIL_RE.sub("[EMAIL]", text)
    text = PHONE_RE.sub("[PHONE]", text)
    text = IP_RE.sub("[IP]", text)
    text = USERPATH_RE.sub(lambda m: f"/{m.group(0).split('/')[1]}/[USER]", text)
    return text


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
            key, val = key.strip(), val.strip()
            try:
                meta[key] = json.loads(val)
            except json.JSONDecodeError:
                meta[key] = val.strip("\"'")
    return meta, body.strip()


def load_rt_documents(csv_path: Path) -> list[dict]:
    df = pd.read_csv(csv_path)
    df["subject_clean"] = df["SubjectNoHTML"].fillna("").astype(str).map(anonymize_text)
    df["body_clean"] = df["TransactionContent"].fillna("").astype(str).map(anonymize_text)
    df["problem_text"] = (df["subject_clean"] + "\n\n" + df["body_clean"]).str.slice(0, 4000)

    df = df[df["problem_text"].str.strip().str.len() > 20]
    df = df.drop_duplicates(subset="problem_text").reset_index(drop=True)

    docs = []
    for row_idx, row in df.iterrows():
        text = normalize_text(row["problem_text"])[:RT_CHUNK_CHARS]
        if not text:
            continue
        docs.append(
            {
                "source_type": "RT ticket",
                "source_id": f"RT row {row_idx}",
                "subject": row["subject_clean"],
                "text": text,
            }
        )
    return docs


def load_markdown_pages(wiki_dir: Path) -> list[dict]:
    manifest = json.loads((wiki_dir / "manifest.json").read_text(encoding="utf-8"))
    pages = []
    for idx, entry in enumerate(manifest, start=1):
        md_path = wiki_dir / entry["file"]
        meta, body = parse_markdown_file(md_path)
        pages.append(
            {
                "doc_id": f"DOC_{idx:02d}",
                "page_id": str(meta.get("page_id") or entry["page_id"]),
                "title": meta.get("title") or entry["title"],
                "breadcrumb": meta.get("breadcrumb") or entry["breadcrumb"],
                "url": meta.get("url", ""),
                "body": body.replace("\r\n", "\n").replace("\r", "\n").strip(),
            }
        )
    return pages


# ---------------------------------------------------------------------------
# Wiki Chunking Variants
# ---------------------------------------------------------------------------

def split_atomic_blocks(text: str) -> list[str]:
    """Split Markdown into atomic blocks: intact code fences, intact tables, and paragraphs."""
    lines = text.splitlines()
    blocks: list[str] = []
    buf: list[str] = []
    in_fence = False
    in_table = False

    def flush():
        nonlocal buf
        chunk = "\n".join(buf).strip()
        if chunk:
            blocks.append(chunk)
        buf = []

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            if not in_fence:
                if buf and not in_table:
                    flush()
                elif in_table:
                    flush()
                    in_table = False
                in_fence = True
                buf.append(line)
            else:
                buf.append(line)
                flush()
                in_fence = False
            continue

        if in_fence:
            buf.append(line)
            continue

        is_table_line = stripped.startswith("|") and stripped.endswith("|")
        if is_table_line:
            if not in_table and buf:
                flush()
            in_table = True
            buf.append(line)
            continue
        elif in_table:
            flush()
            in_table = False

        if not stripped:
            flush()
        else:
            buf.append(line)

    flush()
    return blocks


def pack_blocks_with_header(header: str, blocks: list[str], max_chars: int) -> list[str]:
    """Pack atomic blocks under a shared header without exceeding max_chars."""
    prefix = f"[{header}]\n"
    budget = max(200, max_chars - len(prefix))
    chunks: list[str] = []
    cur: list[str] = []
    cur_len = 0

    for block in blocks:
        # Handle single oversized block (e.g., giant software list or table) line-by-line
        if len(block) > budget:
            if cur:
                chunks.append(prefix + "\n\n".join(cur))
                cur, cur_len = [], 0
            sub_lines: list[str] = []
            sub_len = 0
            for ln in block.splitlines():
                if sub_lines and sub_len + len(ln) + 1 > budget:
                    chunks.append(prefix + "\n".join(sub_lines))
                    sub_lines, sub_len = [ln], len(ln)
                else:
                    sub_lines.append(ln)
                    sub_len += len(ln) + 1
            if sub_lines:
                chunks.append(prefix + "\n".join(sub_lines))
            continue

        sep = 2 if cur else 0
        if cur and cur_len + sep + len(block) > budget:
            chunks.append(prefix + "\n\n".join(cur))
            cur = [block]
            cur_len = len(block)
        else:
            cur.append(block)
            cur_len += sep + len(block)

    if cur:
        chunks.append(prefix + "\n\n".join(cur))
    return chunks


def build_md_fixed_docs(pages: list[dict]) -> list[dict]:
    """Variant 1: Fixed 1200/200 character slicing over clean Markdown (format control)."""
    docs = []
    for p in pages:
        text = normalize_text(p["body"])
        start = 0
        chunk_num = 1
        while start < len(text):
            end = start + FIXED_CHUNK_CHARS
            chunk = text[start:end].strip()
            if chunk:
                docs.append(
                    {
                        "source_type": "Wiki",
                        "source_id": f"{p['doc_id']} ({p['title']}) | fixed chunk {chunk_num}",
                        "doc_id": p["doc_id"],
                        "title": p["title"],
                        "url": p["url"],
                        "subject": "",
                        "text": chunk,
                    }
                )
            if end >= len(text):
                break
            start = end - FIXED_CHUNK_OVERLAP
            chunk_num += 1
    return docs


def build_md_structured_docs(pages: list[dict]) -> list[dict]:
    """Variant 2: Fence-safe Markdown header splitting with breadcrumb prepending and atomic code/tables."""
    docs = []
    header_re = re.compile(r"^(#{1,4})\s+(.+)$")

    for p in pages:
        lines = p["body"].splitlines()
        in_fence = False
        heading_stack: dict[int, str] = {}
        sections: list[tuple[str, list[str]]] = []
        cur_header = p["breadcrumb"]
        cur_lines: list[str] = []

        for line in lines:
            stripped = line.strip()
            if stripped.startswith("```") or stripped.startswith("~~~"):
                in_fence = not in_fence
                cur_lines.append(line)
                continue

            if not in_fence:
                hm = header_re.match(stripped)
                if hm:
                    if "\n".join(cur_lines).strip():
                        sections.append((cur_header, cur_lines))
                    level = len(hm.group(1))
                    h_text = hm.group(2).strip()
                    heading_stack[level] = h_text
                    for k in list(heading_stack.keys()):
                        if k > level:
                            del heading_stack[k]
                    trail = [
                        heading_stack[k]
                        for k in sorted(heading_stack.keys())
                        if heading_stack[k].lower() != p["title"].lower()
                    ]
                    cur_header = (
                        f"{p['breadcrumb']} > {' > '.join(trail)}"
                        if trail
                        else p["breadcrumb"]
                    )
                    cur_lines = []
                    continue

            cur_lines.append(line)

        if "\n".join(cur_lines).strip():
            sections.append((cur_header, cur_lines))

        if not sections:
            sections = [(p["breadcrumb"], lines)]

        chunk_num = 1
        for sec_header, sec_lines in sections:
            blocks = split_atomic_blocks("\n".join(sec_lines))
            if not blocks:
                continue
            packed = pack_blocks_with_header(sec_header, blocks, STRUCTURED_MAX_CHARS)
            for chunk in packed:
                docs.append(
                    {
                        "source_type": "Wiki",
                        "source_id": f"{p['doc_id']} ({p['title']}) | sec chunk {chunk_num}",
                        "doc_id": p["doc_id"],
                        "title": p["title"],
                        "url": p["url"],
                        "subject": "",
                        "text": chunk,
                    }
                )
                chunk_num += 1
    return docs


def build_md_semantic_docs(pages: list[dict], embedder: SentenceTransformer) -> list[dict]:
    """Variant 3: Semantic boundary chunking splitting at local cosine-similarity drops."""
    docs = []
    heading_only_re = re.compile(r"^#{1,4}\s+.+$")

    for p in pages:
        raw_blocks = split_atomic_blocks(p["body"])
        # Attach standalone heading blocks to the following content block so headings aren't orphaned
        blocks: list[str] = []
        pending_heading: list[str] = []
        for b in raw_blocks:
            if "\n" not in b and heading_only_re.match(b.strip()):
                pending_heading.append(b)
            else:
                if pending_heading:
                    blocks.append("\n".join(pending_heading) + "\n\n" + b)
                    pending_heading = []
                else:
                    blocks.append(b)
        if pending_heading:
            if blocks:
                blocks[-1] = blocks[-1] + "\n\n" + "\n".join(pending_heading)
            else:
                blocks.append("\n".join(pending_heading))

        if not blocks:
            continue

        if len(blocks) == 1:
            grouped_chunks = pack_blocks_with_header(p["breadcrumb"], blocks, SEMANTIC_MAX_CHARS)
        else:
            b_embs = embedder.encode(
                blocks,
                batch_size=64,
                show_progress_bar=False,
                convert_to_numpy=True,
                normalize_embeddings=True,
            )
            adj_sims = np.sum(b_embs[:-1] * b_embs[1:], axis=1)
            threshold = float(min(0.55, max(0.35, np.percentile(adj_sims, 25))))

            prefix = f"[{p['breadcrumb']}]\n"
            budget = max(200, SEMANTIC_MAX_CHARS - len(prefix))
            grouped_chunks = []
            cur_group: list[str] = [blocks[0]]
            cur_len = len(blocks[0])

            for i in range(1, len(blocks)):
                blk = blocks[i]
                sim = float(adj_sims[i - 1])
                should_split = (sim < threshold and cur_len >= SEMANTIC_MIN_CHARS) or (
                    cur_len + 2 + len(blk) > budget
                )
                if should_split:
                    grouped_chunks.extend(
                        pack_blocks_with_header(p["breadcrumb"], cur_group, SEMANTIC_MAX_CHARS)
                    )
                    cur_group = [blk]
                    cur_len = len(blk)
                else:
                    cur_group.append(blk)
                    cur_len += 2 + len(blk)

            if cur_group:
                grouped_chunks.extend(
                    pack_blocks_with_header(p["breadcrumb"], cur_group, SEMANTIC_MAX_CHARS)
                )

        for chunk_num, chunk in enumerate(grouped_chunks, start=1):
            docs.append(
                {
                    "source_type": "Wiki",
                    "source_id": f"{p['doc_id']} ({p['title']}) | sem chunk {chunk_num}",
                    "doc_id": p["doc_id"],
                    "title": p["title"],
                    "url": p["url"],
                    "subject": "",
                    "text": chunk,
                }
            )
    return docs


def build_summary_link_docs(summaries_path: Path) -> list[dict]:
    """Variant 4: One dense summary vector per Confluence page with canonical DOC_XX + URL metadata."""
    if not summaries_path.exists():
        raise FileNotFoundError(
            f"Wiki summaries not found at {summaries_path}. Run scripts/build_wiki_summaries.py first."
        )
    records = json.loads(summaries_path.read_text(encoding="utf-8"))
    docs = []
    for rec in records:
        docs.append(
            {
                "source_type": "Wiki",
                "source_id": f"{rec['doc_id']} | {rec['title']}",
                "doc_id": rec["doc_id"],
                "title": rec["title"],
                "url": rec["url"],
                "subject": "",
                "text": f"[{rec['breadcrumb']}]\n{rec['summary']}",
            }
        )
    return docs


# ---------------------------------------------------------------------------
# FAISS Retriever (with static index saving)
# ---------------------------------------------------------------------------

class DenseRetriever:
    def __init__(self, docs: list[dict], embedder: SentenceTransformer, save_dir: Path | None = None):
        self.docs = docs
        self.embedder = embedder
        texts = [d["text"] for d in docs]
        embs = embedder.encode(
            texts,
            batch_size=64,
            show_progress_bar=False,
            convert_to_numpy=True,
            normalize_embeddings=True,
        ).astype(np.float32)
        self.index = faiss.IndexFlatIP(embs.shape[1])
        self.index.add(embs)

        if save_dir is not None:
            save_dir.mkdir(parents=True, exist_ok=True)
            faiss.write_index(self.index, str(save_dir / "index.faiss"))
            with (save_dir / "chunks.jsonl").open("w", encoding="utf-8") as fh:
                for d in docs:
                    fh.write(json.dumps(d, ensure_ascii=False) + "\n")

    def search(self, query: str, top_k: int = TOP_K) -> list[dict]:
        q_emb = self.embedder.encode(
            [query],
            convert_to_numpy=True,
            normalize_embeddings=True,
        ).astype(np.float32)
        scores, indices = self.index.search(q_emb, min(top_k, len(self.docs)))
        results = []
        for rank, (score, idx) in enumerate(zip(scores[0], indices[0]), start=1):
            if idx < 0:
                continue
            doc = self.docs[int(idx)]
            hit = {
                "rank": rank,
                "score": float(score),
                "source_type": doc["source_type"],
                "source_id": doc["source_id"],
                "subject": doc.get("subject", ""),
                "text": doc["text"],
            }
            for extra in ("doc_id", "title", "url"):
                if extra in doc:
                    hit[extra] = doc[extra]
            results.append(hit)
        return results


# ---------------------------------------------------------------------------
# Prompting, Generation, and Deterministic Link Resolution
# ---------------------------------------------------------------------------

def build_messages(variant: str, condition: str, question: str, retrieved: list[dict]) -> list[dict]:
    if variant == "summary_links":
        parts = []
        for i, h in enumerate(retrieved, start=1):
            if h["source_type"] == "Wiki":
                parts.append(
                    f"[Wiki Summary {i}]\n"
                    f"Tag: [[LINK:{h['doc_id']}]]\n"
                    f"Title: {h['title']}\n"
                    f"Summary:\n{h['text']}"
                )
            else:
                parts.append(
                    f"[RT Ticket {i}]\n"
                    f"Source: {h['source_id']}\n"
                    f"Subject: {h['subject']}\n"
                    f"Text:\n{h['text']}"
                )
        context = "\n\n---\n\n".join(parts)
        user_msg = (
            f"User question:\n{question}\n\n"
            f"Retrieved institutional summaries and tickets:\n{context}\n\n"
            "Write a concise sysadmin reply explaining the answer and insert the relevant "
            "[[LINK:DOC_XX]] tag(s) inline wherever a retrieved Wiki page covers the details."
        )
        return [
            {"role": "system", "content": SYSADMIN_LINK_SYSTEM_PROMPT},
            {"role": "user", "content": user_msg},
        ]

    # Standard chipRAG prompts for md_fixed, md_structured, md_semantic
    if condition == "wiki":
        context = "\n\n---\n\n".join(
            f"[Wiki Evidence {i}]\nSource: UMBC HPC Wiki\n"
            f"Location: {h['source_id']}\nContent:\n{h['text']}"
            for i, h in enumerate(retrieved, start=1)
        )
        user_msg = (
            f"User question:\n{question}\n\n"
            f"Retrieved Wiki evidence:\n{context}\n\n"
            "Answer the question using only relevant evidence above. "
            "Cite supporting Wiki sections."
        )
    elif condition == "rt_wiki":
        parts = []
        for i, h in enumerate(retrieved, start=1):
            part = (
                f"[Evidence {i}]\n"
                f"Source type: {h['source_type']}\n"
                f"Source: {h['source_id']}\n"
            )
            if h["subject"]:
                part += f"Subject: {h['subject']}\n"
            part += f"Text:\n{h['text']}"
            parts.append(part)
        context = "\n\n---\n\n".join(parts)
        user_msg = (
            f"User question:\n{question}\n\n"
            f"Retrieved institutional evidence from chip RT tickets and the chip Wiki:\n\n"
            f"{context}\n\n"
            "Answer the question only if the retrieved evidence supports the answer.\n"
            "You may combine information from multiple retrieved RT-ticket and Wiki sources "
            "when they are relevant.\n"
            "Do not invent missing information.\n"
            "If these sources do not contain enough information to answer safely, output "
            f"the following message instead:\n{FALLBACK_MESSAGE}"
        )
    else:
        raise ValueError(f"Unknown condition: {condition}")

    return [
        {"role": "system", "content": BASE_SYSTEM_PROMPT},
        {"role": "user", "content": user_msg},
    ]


def resolve_inline_links(raw_answer: str, retrieved: list[dict]) -> tuple[str, list[str], list[str]]:
    """Deterministically replace [[LINK:DOC_XX]] with [Title](url) ONLY for retrieved docs."""
    retrieved_map = {
        h["doc_id"]: (h["title"], h["url"])
        for h in retrieved
        if h.get("source_type") == "Wiki" and h.get("doc_id") and h.get("url")
    }
    resolved_ids: list[str] = []
    invalid_ids: list[str] = []

    def replacer(match: re.Match) -> str:
        doc_id = match.group(1)
        if doc_id in retrieved_map:
            title, url = retrieved_map[doc_id]
            resolved_ids.append(doc_id)
            return f"[{title}]({url})"
        invalid_ids.append(doc_id)
        return match.group(0)  # Leave untouched so evaluate_runs.py counts unresolved_link_tags

    resolved_text = LINK_TAG_RE.sub(replacer, raw_answer)
    return resolved_text, resolved_ids, invalid_ids


def generate(model, tokenizer, messages: list[dict], max_new_tokens: int) -> tuple[str, int]:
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
            max_new_tokens=max_new_tokens,
            do_sample=False,
            eos_token_id=tokenizer.eos_token_id,
            pad_token_id=pad_id,
        )

    gen_tokens = out[0][inputs["input_ids"].shape[-1]:]
    text = tokenizer.decode(gen_tokens, skip_special_tokens=True).strip()
    return text, int(gen_tokens.shape[0])


def main() -> None:
    parser = argparse.ArgumentParser(description="Run structure-aware Markdown & summary-link chipRAG experiments.")
    parser.add_argument("--benchmark", type=Path, default=DATA_DIR / "benchmark_25.json")
    parser.add_argument("--rt-csv", type=Path, default=DATA_DIR / "allDoitTickets_CLEANED.csv")
    parser.add_argument("--wiki-dir", type=Path, default=DATA_DIR / "wiki_markdown_export")
    parser.add_argument("--summaries-json", type=Path, default=DATA_DIR / "processed" / "wiki_summaries.json")
    parser.add_argument("--index-dir", type=Path, default=DATA_DIR / "indexes")
    parser.add_argument("--results-root", type=Path, default=REPO_ROOT / "results")
    parser.add_argument("--models", nargs="+", choices=list(MODELS.keys()), default=list(MODELS.keys()))
    parser.add_argument("--variants", nargs="+", choices=VARIANTS, default=VARIANTS)
    parser.add_argument("--conditions", nargs="+", choices=CONDITIONS, default=CONDITIONS)
    args = parser.parse_args()

    print(f"CUDA available: {torch.cuda.is_available()}", flush=True)
    if torch.cuda.is_available():
        print(f"GPU: {torch.cuda.get_device_name(0)}", flush=True)
        dtype = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
        device = "cuda"
    else:
        dtype = torch.float32
        device = "cpu"

    questions = json.loads(args.benchmark.read_text(encoding="utf-8"))
    rt_docs = load_rt_documents(args.rt_csv) if "rt_wiki" in args.conditions else []
    md_pages = load_markdown_pages(args.wiki_dir)
    print(f"Loaded {len(questions)} questions | {len(md_pages)} Wiki pages | {len(rt_docs)} RT tickets", flush=True)

    # Pre-build all requested FAISS indexes and pre-retrieve top-k hits (saves GPU VRAM before loading LLMs)
    embedder = SentenceTransformer(EMBED_MODEL, device=device)
    retrieval_cache: dict[tuple[str, str, int], list[dict]] = {}

    for variant in args.variants:
        if variant == "md_fixed":
            wiki_docs = build_md_fixed_docs(md_pages)
        elif variant == "md_structured":
            wiki_docs = build_md_structured_docs(md_pages)
        elif variant == "md_semantic":
            wiki_docs = build_md_semantic_docs(md_pages, embedder)
        elif variant == "summary_links":
            wiki_docs = build_summary_link_docs(args.summaries_json)
        else:
            raise ValueError(f"Unknown variant: {variant}")

        print(f"\n[Index Build] {variant}: {len(wiki_docs)} Wiki chunks", flush=True)
        for cond in args.conditions:
            corpus = wiki_docs if cond == "wiki" else (rt_docs + wiki_docs)
            save_path = args.index_dir / f"{variant}__{cond}"
            retriever = DenseRetriever(corpus, embedder, save_dir=save_path)
            print(f"  Saved FAISS index ({retriever.index.ntotal} vectors) -> {save_path}", flush=True)
            for item in questions:
                retrieval_cache[(variant, cond, item["id"])] = retriever.search(item["question"], top_k=TOP_K)

    del embedder
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()

    # Run generation per model (loads each model once across all variants/conditions)
    for model_key in args.models:
        model_id = MODELS[model_key]
        print(f"\n=== Loading {model_id} ===", flush=True)
        tokenizer = AutoTokenizer.from_pretrained(model_id)
        model = AutoModelForCausalLM.from_pretrained(
            model_id,
            device_map="auto",
            torch_dtype=dtype,
        )
        model.eval()

        for variant in args.variants:
            out_dir = args.results_root / variant
            out_dir.mkdir(parents=True, exist_ok=True)
            max_tok = SUMMARY_MAX_NEW_TOKENS if variant == "summary_links" else MAX_NEW_TOKENS

            for cond in args.conditions:
                out_file = out_dir / f"{model_key}__{cond}.jsonl"
                print(f"\n--- Running {variant} | {model_key} | {cond} -> {out_file} ---", flush=True)
                with out_file.open("w", encoding="utf-8") as fh:
                    for item in questions:
                        q_id = item["id"]
                        q_text = item["question"]
                        retrieved = retrieval_cache[(variant, cond, q_id)]
                        messages = build_messages(variant, cond, q_text, retrieved)

                        t0 = time.time()
                        raw_answer, out_tokens = generate(model, tokenizer, messages, max_new_tokens=max_tok)
                        elapsed = round(time.time() - t0, 2)

                        resolved_ids: list[str] = []
                        invalid_ids: list[str] = []
                        if variant == "summary_links":
                            answer, resolved_ids, invalid_ids = resolve_inline_links(raw_answer, retrieved)
                        else:
                            answer = raw_answer

                        record = {
                            "variant": variant,
                            "question_id": q_id,
                            "question": q_text,
                            "human_reference": item["human_reference"],
                            "model_key": model_key,
                            "model_id": model_id,
                            "condition": cond,
                            "answer": answer,
                            "latency_sec": elapsed,
                            "output_tokens": out_tokens,
                            "retrieved": retrieved,
                        }
                        if variant == "summary_links":
                            record["raw_answer"] = raw_answer
                            record["resolved_doc_ids"] = resolved_ids
                            record["invalid_link_tags"] = invalid_ids

                        fh.write(json.dumps(record, ensure_ascii=False) + "\n")
                        fh.flush()
                        link_note = (
                            f" | links={len(resolved_ids)} bad={len(invalid_ids)}"
                            if variant == "summary_links"
                            else ""
                        )
                        print(f"  [Q{q_id:02d}] {elapsed:.1f}s | {out_tokens} tok{link_note}", flush=True)

        del model, tokenizer
        gc.collect()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()

    print("\nAll experiment variants completed successfully.", flush=True)


if __name__ == "__main__":
    main()