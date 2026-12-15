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
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
from transformers import AutoModelForCausalLM, AutoTokenizer

REPO_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = REPO_ROOT / "data"

MODELS = {
    "qwen": "Qwen/Qwen2.5-3B-Instruct",
    "mistral": "mistralai/Mistral-7B-Instruct-v0.3",
}

CONDITIONS = ["no_rag", "rt", "wiki", "rt_wiki"]

EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
TOP_K = 3
RT_CHUNK_CHARS = 1500
WIKI_CHUNK_CHARS = 1200
WIKI_CHUNK_OVERLAP = 200
MAX_NEW_TOKENS = 768

BASE_SYSTEM_PROMPT = """You are a support assistant for the UMBC chip HPC cluster.
Use only the retrieved institutional evidence for site-specific facts.
Do not invent commands, paths, partitions, accounts, policies, or system details.
Give safe, step-by-step instructions when the evidence supports them.
If the evidence is insufficient, clearly state what information is missing.
Provide a detailed answer with at least 5 numbered steps.
Explain each step clearly in 2-3 sentences.
Always complete your response fully. Do not stop mid-sentence."""

NO_RAG_SYSTEM_PROMPT = (
    BASE_SYSTEM_PROMPT
    + "\nNo external knowledge base is available in this baseline mode."
)

FALLBACK_MESSAGE = (
    "I could not find enough reliable information in the chip RT ticket "
    "and Wiki knowledge base to answer this question safely. "
    "Please submit a chip/HPC help ticket so the support team can assist you."
)

EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
PHONE_RE = re.compile(
    r"\b(?:\+?1[-.\s]?)?(?:\(?\d{3}\)?[-.\s]?)\d{3}[-.\s]?\d{4}\b"
)
IP_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
USERPATH_RE = re.compile(r"/(?:users|home|nfs/users)/[^/\s]+")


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
    text = USERPATH_RE.sub(
        lambda m: f"/{m.group(0).split('/')[1]}/[USER]", text
    )
    return text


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


def chunk_fixed_chars(text: str, chunk_size: int, overlap: int) -> list[str]:
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        if end >= len(text):
            break
        start = end - overlap
    return chunks


def load_wiki_pdf_documents(pdf_path: Path) -> list[dict]:
    if not pdf_path.exists():
        raise FileNotFoundError(
            f"Wiki PDF not found at {pdf_path}. Pass --wiki-pdf /path/to/wiki.pdf"
        )
    reader = PdfReader(str(pdf_path))
    docs = []
    for page_num, page in enumerate(reader.pages, start=1):
        text = normalize_text(page.extract_text() or "")
        if not text:
            continue
        for chunk_num, chunk in enumerate(
            chunk_fixed_chars(text, WIKI_CHUNK_CHARS, WIKI_CHUNK_OVERLAP), start=1
        ):
            docs.append(
                {
                    "source_type": "Wiki",
                    "source_id": f"Wiki page {page_num}, chunk {chunk_num}",
                    "subject": "",
                    "text": chunk,
                }
            )
    return docs


class DenseRetriever:
    def __init__(self, docs: list[dict], embedder: SentenceTransformer):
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
            results.append(
                {
                    "rank": rank,
                    "score": float(score),
                    "source_type": doc["source_type"],
                    "source_id": doc["source_id"],
                    "subject": doc["subject"],
                    "text": doc["text"],
                }
            )
        return results


def build_messages(condition: str, question: str, retrieved: list[dict]) -> list[dict]:
    if condition == "no_rag":
        return [
            {"role": "system", "content": NO_RAG_SYSTEM_PROMPT},
            {"role": "user", "content": question},
        ]

    if condition == "rt":
        context = "\n\n---\n\n".join(
            f"[Ticket {i}]\nSubject: {h['subject']}\nText: {h['text']}"
            for i, h in enumerate(retrieved, start=1)
        )
        user_msg = (
            f"User question:\n{question}\n\n"
            f"Evidence retrieved from the RT ticket knowledge base:\n{context}\n\n"
            "Use the retrieved evidence when relevant.\n"
            "If the evidence is insufficient, say what information is missing."
        )
    elif condition == "wiki":
        context = "\n\n---\n\n".join(
            f"[Wiki Evidence {i}]\nSource: UMBC HPC Wiki PDF\n"
            f"Location: {h['source_id']}\nContent:\n{h['text']}"
            for i, h in enumerate(retrieved, start=1)
        )
        user_msg = (
            f"User question:\n{question}\n\n"
            f"Retrieved Wiki evidence:\n{context}\n\n"
            "Answer the question using only relevant evidence above. "
            "Cite supporting PDF page numbers."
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


def generate(model, tokenizer, messages: list[dict]) -> tuple[str, int]:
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
            max_new_tokens=MAX_NEW_TOKENS,
            do_sample=False,
            eos_token_id=tokenizer.eos_token_id,
            pad_token_id=pad_id,
        )

    gen_tokens = out[0][inputs["input_ids"].shape[-1]:]
    text = tokenizer.decode(gen_tokens, skip_special_tokens=True).strip()
    return text, int(gen_tokens.shape[0])


def main() -> None:
    parser = argparse.ArgumentParser(description="Run chipRAG baseline batch evaluation.")
    parser.add_argument("--benchmark", type=Path, default=DATA_DIR / "benchmark_25.json")
    parser.add_argument("--rt-csv", type=Path, default=DATA_DIR / "allDoitTickets_CLEANED.csv")
    parser.add_argument("--wiki-pdf", type=Path, default=DATA_DIR / "wiki_data.pdf")
    parser.add_argument("--out-dir", type=Path, default=REPO_ROOT / "results" / "baseline")
    parser.add_argument("--models", nargs="+", choices=list(MODELS.keys()), default=list(MODELS.keys()))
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
    print(f"Loaded {len(questions)} benchmark questions.", flush=True)

    # Build retrievers only for requested RAG conditions
    need_rt = any(c in {"rt", "rt_wiki"} for c in args.conditions)
    need_wiki = any(c in {"wiki", "rt_wiki"} for c in args.conditions)

    rt_docs = load_rt_documents(args.rt_csv) if need_rt else []
    wiki_docs = load_wiki_pdf_documents(args.wiki_pdf) if need_wiki else []
    if need_rt:
        print(f"RT chunks: {len(rt_docs)}", flush=True)
    if need_wiki:
        print(f"Wiki PDF chunks: {len(wiki_docs)}", flush=True)

    retrievers: dict[str, DenseRetriever] = {}
    if need_rt or need_wiki:
        embedder = SentenceTransformer(EMBED_MODEL, device=device)
        if "rt" in args.conditions:
            retrievers["rt"] = DenseRetriever(rt_docs, embedder)
        if "wiki" in args.conditions:
            retrievers["wiki"] = DenseRetriever(wiki_docs, embedder)
        if "rt_wiki" in args.conditions:
            retrievers["rt_wiki"] = DenseRetriever(rt_docs + wiki_docs, embedder)
        del embedder
        torch.cuda.empty_cache()

    args.out_dir.mkdir(parents=True, exist_ok=True)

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

        for cond in args.conditions:
            out_file = args.out_dir / f"{model_key}__{cond}.jsonl"
            print(f"\n--- Running {model_key} | {cond} -> {out_file} ---", flush=True)
            with out_file.open("w", encoding="utf-8") as f:
                for item in questions:
                    q_id = item["id"]
                    q_text = item["question"]
                    retrieved = (
                        retrievers[cond].search(q_text, top_k=TOP_K)
                        if cond in retrievers
                        else []
                    )
                    messages = build_messages(cond, q_text, retrieved)
                    t0 = time.time()
                    answer, out_tokens = generate(model, tokenizer, messages)
                    elapsed = round(time.time() - t0, 2)

                    record = {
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
                    f.write(json.dumps(record, ensure_ascii=False) + "\n")
                    f.flush()
                    print(f"  [Q{q_id:02d}] {elapsed:.1f}s | {out_tokens} tokens", flush=True)

        del model, tokenizer
        gc.collect()
        torch.cuda.empty_cache()

    print("\nAll requested baseline runs completed successfully.", flush=True)


if __name__ == "__main__":
    main()