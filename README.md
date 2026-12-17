# chipRAG — CMSC 671 Course Project Fork

> **This repository is a course-project fork of the upstream chipRAG research repository, [big-data-lab-umbc/chipRAG](https://github.com/big-data-lab-umbc/chipRAG).** The research, benchmark, and original experiment scripts belong to the upstream authors (Tartela Tabassum, Elliot Gobbert, Roy Prouty, and Jianwu Wang). The upstream paper is *Benchmarking Large Language Models with Institutional Knowledge-Based Retrieval-Augmented Generation for High-Performance Computing User Support* (to appear in IEEE BigData 2026).

## About this fork

This fork supports Elliot Gobbert's final project for **CMSC 671** at UMBC, *Structure-Aware Document Chunking for Institutional Retrieval-Augmented Generation in High-Performance Computing*.

The upstream chipRAG study found that naive RAG did not consistently improve expert-perceived answer quality on UMBC chip HPC support questions. One suspected cause is document preprocessing: the wiki PDF was split into fixed 1,200-character chunks with no regard for section boundaries, which can sever multi-step commands and strip their parent-section context. The course project isolates that preprocessing step.

### Project scope (from the project proposal) and what exists today

The proposal planned four pieces of work. This is how each one maps onto the code in the repo:

| Proposal item | Status in this repo |
|---|---|
| Structure-aware wiki chunking | **Implemented, with one change from the proposal.** Three variants run over the Markdown wiki export (`data/wiki_markdown_export/`) rather than the PDF: `md_fixed` (1200/200 character control), `md_structured` (header-aware splitting with the breadcrumb prepended, code fences and tables kept intact) and `md_semantic` (splits at local cosine-similarity drops with `all-MiniLM-L6-v2`). PyMuPDF font-based header splitting is not used. |
| Summary + links variant | **Implemented, added beyond the proposal.** `summary_links` indexes one LLM-written summary per wiki page and tells the model to cite pages as `[[LINK:DOC_XX]]` tags that are resolved to URLs afterwards. It uses a different, shorter-answer prompt and a 384-token cap, so it is not a pure chunking change. |
| Structured ticket representations (Problem / Environment / Resolution) | **Not implemented.** RT tickets are still indexed as 1,500-character truncated text, exactly as upstream. |
| Re-run of the 25 questions on Qwen2.5-3B and Mistral-7B, with a three-tier automated evaluation | **Implemented.** The 8 upstream configurations are re-run as a baseline, the 4 new variants are run on Wiki-only and Wiki+RT, and everything is scored with retrieval diagnostics, BERTScore / ROUGE-L / cosine similarity against the human answers, and regex plus LLM-judge safety checks. The judge is Qwen2.5-32B-Instruct, not the Llama-3.1-70B named in the proposal. |

### Hugging Face models used

All models are downloaded from the Hugging Face Hub and run locally on the cluster. Nothing is sent to an external API.

| Model | Role | Used by |
|---|---|---|
| [`Qwen/Qwen2.5-3B-Instruct`](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct) | Answer generation | `code/V_Qwen_*.py`, `scripts/run_baseline.py`, `scripts/run_experiments.py` |
| [`mistralai/Mistral-7B-Instruct-v0.3`](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3) | Answer generation. Gated on Hugging Face, so you must accept the license and supply your own token (`HF_TOKEN` or `huggingface-cli login`). | `code/V_Mistral_*.py`, `scripts/run_baseline.py`, `scripts/run_experiments.py` |
| [`sentence-transformers/all-MiniLM-L6-v2`](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) | 384-dimensional embeddings for FAISS retrieval, semantic chunking, and the answer-vs-human-reference cosine metric | every RAG script, `scripts/evaluate_runs.py` |
| [`Qwen/Qwen2.5-32B-Instruct`](https://huggingface.co/Qwen/Qwen2.5-32B-Instruct) | (1) Writes the per-page wiki summaries for `summary_links`. (2) Acts as the LLM judge for faithfulness, policy compliance and command grounding. Loaded in 4-bit NF4 with `bitsandbytes`. | `scripts/build_wiki_summaries.py`, `scripts/evaluate_runs.py` |
| [`roberta-large`](https://huggingface.co/roberta-large) | Underlying model for BERTScore. It is not set in this repo's code; it is the default that the `bert-score` package selects for `lang="en"`. | `scripts/evaluate_runs.py` |

The two generation models and the embedding model match the upstream paper. The 32B summarizer/judge and the BERTScore model are specific to this fork's evaluation.

### Current status

| Item | Status |
|---|---|
| Upstream experiment scripts (`code/`) | Included, with paths made repo-relative |
| Baseline re-run of all 8 upstream configurations (`scripts/run_baseline.py`) | Done; outputs in `results/baseline/` |
| 4 new variants x 2 models x 2 conditions (`scripts/run_experiments.py`) | Done; outputs in `results/md_fixed/`, `results/md_structured/`, `results/md_semantic/`, `results/summary_links/` |
| Automated evaluation (`scripts/evaluate_runs.py`) | Done; outputs in `results/eval_baseline/`, `results/eval_experiments/`, `results/eval_all_summary.*` |
| Statistics and figures (`scripts/analyze_results.py`) | Done; outputs in `results/analysis/` |
| Structured ticket representations | Not implemented |

The upstream human-evaluation data is not part of this fork, and the Qualtrics exports are unavailable, so the scripts in `postprocessing/` are kept for reference but cannot be re-run here.

### Repository layout

```
data/             inputs
                    allDoitTickets_CLEANED.csv   RT tickets (NOT in GitHub, see below)
                    human_responses.md           human reference answers (NOT in GitHub)
                    wiki_data.pdf                HPC wiki PDF export (baseline Wiki source)
                    wiki_markdown_export/        Markdown wiki export + manifest.json (67 pages)
                    benchmark_questions.txt      the 25 benchmark questions
                    benchmark_25.json            questions + human references, built by prepare_benchmark.py
                    processed/, indexes/         generated at run time (gitignored): wiki_summaries.json, FAISS indexes
code/             the 8 original paper scripts (V_{Qwen,Mistral}_{Baseline_LLM,RT,Wiki,RT_Wiki}.py)
scripts/          this fork's pipeline (table below)
slurm/            Slurm job scripts for the chip cluster (table below)
logs/             Slurm output (gitignored)
results/          all generated outputs (table below)
postprocessing/   upstream statistical-analysis scripts and outputs (reference only)
```

### Scripts

| Script | Purpose |
|---|---|
| `scripts/export_confluence_wiki.py` | Crawls the Confluence wiki through its API and writes `data/wiki_markdown_export/`. Needs `CONFLUENCE_EMAIL` and `CONFLUENCE_API_TOKEN`. |
| `scripts/prepare_benchmark.py` | Builds `data/benchmark_25.json` from `data/human_responses.md` (preferred) or `data/benchmark_questions.txt`. |
| `scripts/run_baseline.py` | Batch re-run of the 8 upstream configurations (2 models x no-RAG / RT / Wiki / RT+Wiki) over the wiki PDF. Writes `results/baseline/*.jsonl`. |
| `scripts/build_wiki_summaries.py` | Writes one dense summary per wiki page with Qwen2.5-32B-Instruct. Output: `data/processed/wiki_summaries.json`. Skipped if the file exists (`--force` to rebuild). |
| `scripts/run_experiments.py` | Builds the FAISS indexes and runs the 4 new variants (`md_fixed`, `md_structured`, `md_semantic`, `summary_links`) for both models under Wiki-only and Wiki+RT. Writes `results/<variant>/*.jsonl`. |
| `scripts/evaluate_runs.py` | Scores generated answers: retrieval diagnostics, cosine / BERTScore / ROUGE-L against the human answer, command-grounding and unsafe-command regexes, and (with `--run-judge`) the Qwen2.5-32B judge. |
| `scripts/analyze_results.py` | Friedman and Holm-adjusted Wilcoxon tests across variants, chunk-granularity diagnostics, failure-case tables and figures. |

### Slurm jobs

Run `setup_env` once, then the others in this order. All of them find the repo root themselves, so they can be submitted from the repo root (`sbatch slurm/<name>.slurm`) or from inside `slurm/`.

| Job | Cluster | What it does |
|---|---|---|
| `slurm/setup_env.slurm` | chip-cpu | Creates the single shared virtual environment from `requirements.txt` and builds `benchmark_25.json`. |
| `slurm/run_baseline.slurm` | chip-gpu | `prepare_benchmark.py`, then `run_baseline.py`. |
| `slurm/run_experiments.slurm` | chip-gpu | `build_wiki_summaries.py`, then `run_experiments.py` for all four variants. |
| `slurm/evaluate_runs.slurm` | chip-gpu | Evaluates `results/baseline/` into `results/eval_baseline/` (with the LLM judge). |
| `slurm/evaluate_experiments.slurm` | chip-gpu | Evaluates the four variant folders into `results/eval_experiments/`, then merges baseline and variant summaries into `results/eval_all_summary.*`. |
| `slurm/analyze_results.slurm` | chip-cpu | Runs `analyze_results.py` into `results/analysis/`. |

### Results

| Path | Contents |
|---|---|
| `results/baseline/` | Answers for the 8 upstream configurations from `run_baseline.py` (+ `logs/`, the archived Slurm logs from that run). |
| `results/md_fixed/`, `results/md_structured/`, `results/md_semantic/`, `results/summary_links/` | Answers for each new variant: `<model>__wiki.jsonl` and `<model>__rt_wiki.jsonl`. |
| `results/eval_baseline/`, `results/eval_experiments/` | Per-question scores (`per_question_eval.csv/.jsonl`) and aggregated `summary_metrics.csv/.md`. |
| `results/eval_all_summary.csv/.md` | Baseline and variant summaries merged into one table. |
| `results/analysis/` | `master_summary`, `variant_summary`, `friedman_tests`, `wilcoxon_holm`, `diagnostics_report.md` (includes the chunk-granularity table), `failure_cases_q2_q21.csv`, and `figures/`. |
| `results/paper_scripts/` | Answer logs written by the eight `code/V_*.py` scripts when run (created at run time). |

Everything runs on UMBC's chip cluster; see [REPRODUCIBILITY.md](REPRODUCIBILITY.md) for the environment and how to submit jobs. All dependencies are in a single `requirements.txt`, installed into one virtual environment by `slurm/setup_env.slurm`.

### Internal RT ticket data is not in this repository

The raw internal Request Tracker (RT) ticket data is **not** reflected in the GitHub repository:

- `data/allDoitTickets_CLEANED.csv` (486 anonymized tickets from Jan-Nov 2025) is gitignored and has never been committed. It contains restricted institutional information and must not be shared or pushed.
- `data/human_responses.md` is also gitignored.
- To reproduce any run that uses RT tickets (`rt`, `rt_wiki`, and the paper scripts `V_*_RT*.py`), you must supply that CSV at `data/allDoitTickets_CLEANED.csv` with the columns `TicketID`, `CreatedDate`, `SubjectNoHTML` and `TransactionContent`. Wiki-only runs do not need it.
- The tickets are regex-anonymized at load time (emails, phone numbers, IP addresses and `/users/<name>` paths). That is a best-effort filter, not a guarantee.

**Caveat:** the generated result files do include text from the tickets. Each `rt` and `rt_wiki` record stores its top-3 retrieved evidence snippets, so about 430 retrieved ticket excerpts of up to 1,500 characters appear in the tracked answer files under `results/`. Each one is stored again in the per-question eval files (`results/eval_*/per_question_eval.*`), and some also appear in `results/analysis/failure_cases_q2_q21.csv`. They went through the same anonymization, but they are derived from internal data. Review them with the data owners before making the repository public.

The wiki export (`data/wiki_data.pdf` and `data/wiki_markdown_export/`) is committed to this repository. It is internal documentation, so check it as well before making the repository public.

---

# Upstream chipRAG README

*The remainder of this file is the upstream project README, kept for context. Its paths and links have been updated to this fork's layout.*


# Abstract
Large Language Models (LLMs) offer promising capabilities for technical support but often lack institutional knowledge required for reliable high-performance computing (HPC) user assistance. Retrieval-Augmented Generation (RAG) incorporates external knowledge into LLM responses, but its effectiveness may depend on the knowledge source. This study presents chipRAG, an institutional HPC support benchmarking framework investigating how knowledge sources affect expert-perceived response quality. We evaluated two LLMs, namely Qwen2.5-3B and Mistral-7B, under four configurations: no RAG, historical support-ticket RAG, procedural wiki RAG, and combined ticket+wiki RAG. Eight LLM configurations and a human reference were assessed using 25 HPC support questions and seven criteria: relevance, HPC specificity, actionability, correctness, site-policy compliance, hallucination avoidance, and noise-copying avoidance. Five HPC experts completed 40 survey submissions, yielding 6,982 valid criterion-level ratings on a five-point Likert scale. Friedman tests and planned Holm-adjusted Wilcoxon signed-rank comparisons examined differences among configurations and between LLM-generated and human reference responses. Results indicate that wiki-based RAG generally received more favorable ratings on several technical criteria, particularly for Mistral-7B, whereas historical support-ticket RAG showed limited and inconsistent benefits. Combining support tickets and procedural wiki documentation did not consistently outperform individual knowledge sources. Human reference responses received significantly higher ratings than all eight LLM configurations on five of seven evaluation criteria under criterion-level Holm adjustment. Differences in relevance were less consistent, while no significant differences were detected for actionability. These findings highlight the importance of knowledge-source selection and domain-specific expert evaluation when developing RAG-based HPC support systems.

# chipRAG:Benchmarking Large Language Models with Institutional Knowledge-Based Retrieval-Augmented Generation for High-Performance Computing User Support

## Overview

**chipRAG** is a research framework developed at the University of Maryland, Baltimore County (UMBC) to investigate how Retrieval-Augmented Generation (RAG) affects the quality of Large Language Model (LLM) responses for High-Performance Computing (HPC) user support.

The project evaluates whether institutional knowledge retrieved from historical support tickets, procedural Wiki documentation, or both can improve LLM-generated technical support responses.

Two open-source LLMs are evaluated under four retrieval configurations each, resulting in eight LLM systems. Their responses are compared with human-written reference answers using expert evaluations.

This repository is intended to support the transparency, documentation, and reproducibility of the chipRAG experiments.

## Research Questions

**RQ1 — Knowledge-source effects**

How do historical support tickets and procedural Wiki documentation, individually and in combination, affect perceived response quality compared with responses generated without retrieval grounding?

**RQ2 — Human versus LLM responses**

How does the perceived quality of retrieval-grounded LLM responses compare with human-written reference responses across HPC-specific evaluation criteria?

## Models and Experimental Configurations

The following models were evaluated:

- Qwen2.5-3B-Instruct
- Mistral-7B-Instruct-v0.3

Each model was evaluated under four configurations:

| Configuration | Knowledge Source |
|---|---|
| No RAG | Model without retrieval |
| RT RAG | Historical support tickets |
| Wiki RAG | Procedural Wiki documentation |
| RT + Wiki RAG | Combined ticket and Wiki knowledge |

In addition to these eight configurations, human-written reference responses were included as a ninth comparison condition.

## Retrieval Pipeline

The retrieval pipeline includes:

1. Preprocessing institutional knowledge sources.
2. Splitting the retrieved knowledge into text chunks.
3. Generating dense vector embeddings.
4. Indexing embeddings using FAISS.
5. Retrieving the three most similar chunks for each user question.
6. Constructing prompts using the user question, retrieved context, and HPC-specific instructions.
7. Generating responses using locally hosted LLMs.

### Retrieval Settings

| Parameter | Configuration |
|---|---|
| Embedding model | `sentence-transformers/all-MiniLM-L6-v2` |
| Vector database | FAISS |
| FAISS index | `IndexFlatIP` |
| Embedding dimension | 384 |
| Similarity | Cosine similarity via normalized embeddings |
| Top-k retrieval | 3 |
| Wiki chunk size | Approximately 1,200 characters |
| Wiki chunk overlap | 200 characters |
| RT chunk size | Up to 1,500 characters |
| Similarity threshold | No minimum threshold |
| Inference sampling | `do_sample=False` |
| Maximum new tokens | Up to 768 |

For combined RT + Wiki retrieval, documents from both sources are indexed together, and the top three chunks are selected overall rather than separately from each source.

## Institutional Knowledge Sources

### Historical RT Support Tickets

The original Request Tracker (RT) export contained 17,613 records spanning January 2020 through July 2026.

The retrieval corpus was restricted to tickets from January 2025 onward to reflect the chip HPC environment. After filtering, manual screening, and deduplication, the final corpus contained **486 support tickets**.

### HPC Wiki Documentation

The second knowledge source consists of procedural HPC documentation describing cluster usage, job submission, software environments, and related support procedures.

Wiki documentation was exported and converted into text for indexing and retrieval.

**Data availability:** Institutional support tickets and internal documentation may contain sensitive or restricted information. Thus, raw institutional data should not be publicly distributed.
## Experimental Environment

Experiments were conducted on UMBC's chip HPC cluster using locally hosted language models.

Key technologies:

- Python
- Hugging Face Transformers
- PyTorch
- Sentence Transformers
- FAISS
- Slurm workload manager
- NVIDIA GPU resources

Local inference was used to process institutional support information without transmitting the underlying knowledge corpus to external commercial LLM services.

## Evaluation Methodology

The evaluation included:

| Component | Description |
|---|---|
| Benchmark questions | 25 HPC support questions |
| LLM configurations | 8 |
| Human reference | 1 |
| Total comparison systems | 9 |
| HPC expert evaluators | 5 |
| Completed survey submissions | 40 |
| Valid criterion ratings | 6,982 |
| Rating scale | 1–5 Likert-type scale |

The questions cover common HPC support scenarios such as job scheduling, GPU requests, storage limitations, software environments, and Slurm troubleshooting.

### Evaluation Criteria

Experts rated each response using seven criteria:

1. **Relevance:** How well the response addresses the question.
2. **HPC Specificity:** Whether the response provides appropriate HPC-specific guidance.
3. **Actionability:** Whether the response provides useful steps or instructions.
4. **Correctness:** Whether the technical information appears accurate.
5. **Site-Policy Compliance:** Whether the response follows institutional HPC policies.
6. **Hallucination Avoidance:** Whether the response avoids unsupported or fabricated information.
7. **Noise Copying Avoidance:** Whether the response avoids irrelevant retrieved details.

Higher scores indicate better perceived response quality.

## Statistical Analysis

The statistical analysis uses question-level mean ratings for each system and evaluation criterion.

The following methods were applied:

- **Friedman test:** Compare retrieval configurations across matched benchmark questions.
- **Wilcoxon signed-rank test:** Evaluate planned paired comparisons between configurations.
- **Holm correction:** Adjust for multiple statistical comparisons.
- **Kendall's W:** Describe effect size for Friedman tests.
Statistical significance was evaluated at α = 0.05.



## Experimental Results

### Response-Quality Ratings by System

The following table reports the mean response-quality ratings, standard deviation (SD), and number of valid ratings (N) for each system across seven evaluation criteria.

| System / Condition | Relevance | HPC Specificity | Actionability | Correctness | Site-Policy Compliance | Hallucination Avoidance | Noise Copying Avoidance |
|---|---|---|---|---|---|---|---|
| Qwen2.5-3B (No RAG) | 3.73 ± 1.02 (109) | 3.28 ± 1.05 (109) | 3.03 ± 1.08 (109) | 2.78 ± 1.00 (100) | 2.72 ± 1.13 (109) | 2.83 ± 1.25 (109) | 3.02 ± 1.13 (109) |
| Qwen2.5-3B + RT | 3.41 ± 1.04 (108) | 3.41 ± 1.00 (108) | 2.90 ± 1.13 (108) | 2.97 ± 1.02 (108) | 3.06 ± 1.15 (108) | 2.72 ± 1.22 (108) | 2.62 ± 1.12 (108) |
| Qwen2.5-3B + Wiki | 3.74 ± 0.91 (106) | 3.58 ± 0.99 (106) | 3.20 ± 1.11 (106) | 3.13 ± 1.03 (102) | 3.18 ± 1.09 (106) | 3.14 ± 1.31 (106) | 3.09 ± 1.15 (106) |
| Qwen2.5-3B + RT+Wiki | 3.65 ± 1.17 (114) | 3.63 ± 1.06 (114) | 3.09 ± 1.14 (114) | 3.27 ± 1.16 (110) | 3.28 ± 1.22 (114) | 3.07 ± 1.29 (114) | 3.16 ± 1.25 (114) |
| Mistral-7B (No RAG) | 3.46 ± 1.11 (110) | 3.42 ± 1.16 (110) | 2.81 ± 1.11 (110) | 2.86 ± 1.10 (110) | 2.95 ± 1.19 (110) | 2.75 ± 1.20 (110) | 2.97 ± 1.13 (110) |
| Mistral-7B + RT | 3.34 ± 0.93 (114) | 3.59 ± 0.90 (114) | 2.96 ± 0.99 (114) | 2.94 ± 0.92 (114) | 3.00 ± 1.06 (114) | 2.89 ± 1.13 (114) | 2.56 ± 0.99 (114) |
| Mistral-7B + Wiki | 3.69 ± 0.96 (113) | 3.85 ± 0.95 (114) | 3.26 ± 1.09 (114) | 3.30 ± 0.98 (114) | 3.48 ± 1.07 (114) | 3.26 ± 1.21 (114) | 3.32 ± 1.13 (114) |
| Mistral-7B + RT+Wiki | 3.64 ± 0.96 (113) | 3.70 ± 0.96 (113) | 3.23 ± 0.94 (113) | 3.14 ± 0.93 (113) | 3.27 ± 1.10 (113) | 3.11 ± 1.16 (113) | 3.06 ± 0.99 (113) |
| **Human Reference** | **3.96 ± 1.06 (112)** | **4.17 ± 1.04 (112)** | 3.19 ± 1.31 (112) | **4.12 ± 1.14 (112)** | **4.12 ± 1.08 (112)** | **4.25 ± 1.04 (112)** | **4.19 ± 1.13 (112)** |

**Note:** Values are presented as mean ± standard deviation (N valid ratings). Ratings range from 1 to 5, with higher scores indicating better perceived response quality. Hallucination Avoidance and Noise Copying Avoidance are positively oriented criteria, meaning higher ratings indicate better avoidance. N represents the number of valid ratings, not the number of independent evaluators.



## Summary of Findings

The experiments suggest that retrieval grounding does not consistently improve perceived response quality across all criteria.

- Wiki-grounded retrieval produced favorable results for Mistral-7B on several HPC-specific evaluation criteria.
- Ticket-only retrieval produced limited and inconsistent improvements.
- Combining support tickets and Wiki documentation did not consistently outperform using Wiki documentation alone.
- Human reference responses received significantly higher ratings than the LLM configurations on five technical-reliability criteria after multiple-comparison adjustment.
- Low inter-rater agreement and the institution-specific evaluation setting limit the generalizability of the findings.

These results highlight the importance of knowledge-source selection and domain-specific evaluation when developing RAG systems for institutional technical support.

## Reproducibility

The experimental implementation consists of eight model-configuration scripts, corresponding to the two LLMs and four retrieval conditions. For the experimental environment, dependencies, GPU allocation, and execution instructions, see the [Reproducibility Guide](REPRODUCIBILITY.md).
- [Experiment Scripts](code/)
- [Baseline Batch Pipeline](scripts/) and [Slurm Job Scripts](slurm/)
- [Statistical Results](postprocessing/)
- [25 Benchmark Questions](data/benchmark_questions.txt)

**Repository status:** Experimental scripts, dependency specifications, and approved reproducibility artifacts will be documented as they become available. This README does not imply that restricted institutional datasets are publicly available.

## Limitations

This study uses 25 benchmark questions and expert ratings from one institution. The evaluation measures expert-perceived response quality rather than independently verified technical outcomes. Repeated evaluation by a small expert group and low inter-rater agreement also require cautious interpretation.

## Citation

If you use this project in your research, please cite the associated chipRAG research paper.

*Full paper title, author list, publication venue, and DOI will be added when publication details are finalized.*

## Acknowledgment

This research data was conducted at the University of Maryland, Baltimore County (UMBC) DoIt HPCF. The research, experimental design, code, diagrams, and manuscript were developed by the authors. Anthropic Claude and AI tools accessed through OpenWebUI provided limited assistance with debugging, setting up the Ollama environment, and organizing author-written code. Google Gemini was used to standardize the writing style of human reference responses, as described in the methodology. The authors reviewed the AI-assisted changes and retain full responsibility for the final manuscript and research findings.
