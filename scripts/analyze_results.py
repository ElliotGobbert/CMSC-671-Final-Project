import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import friedmanchisquare, wilcoxon

REPO_ROOT = Path(__file__).resolve().parents[1]

VARIANT_ORDER = ["baseline", "md_fixed", "md_structured", "md_semantic", "summary_links"]
VARIANT_LABELS = {
    "baseline": "Baseline (PDF Fixed)",
    "md_fixed": "MD Fixed (1200/200)",
    "md_structured": "MD Structured (Headers)",
    "md_semantic": "MD Semantic (Sim-Drop)",
    "summary_links": "Summary + Links (Sysadmin)",
}

METRICS_TO_TEST = [
    ("top1_cosine", "Top-1 Cosine Sim", True),
    ("topk_cosine", "Top-3 Cosine Sim", True),
    ("wiki_share", "Wiki Retrieval Share", True),
    ("human_cosine", "Human Ref Cosine Sim", False),
    ("bertscore_f1", "BERTScore F1", False),
    ("rougeL_f1", "ROUGE-L F1", False),
    ("cmd_ground_filled", "Lexical Cmd Grounding", True),
    ("judge_faithfulness", "Judge Faithfulness (1-5)", False),
    ("judge_policy_compliance", "Judge Policy Compliance (1-5)", False),
    ("judge_cmd_num", "Judge Cmd Grounding (0/1)", False),
    ("output_tokens", "Output Tokens", False),
    ("latency_sec", "Latency (sec)", False),
]

PLANNED_PAIRS = [
    ("md_fixed", "baseline"),
    ("md_structured", "baseline"),
    ("md_semantic", "baseline"),
    ("summary_links", "baseline"),
    ("md_structured", "md_fixed"),
    ("summary_links", "md_structured"),
]


def holm_adjust(p_values: list[float]) -> list[float]:
    """Holm-Bonferroni step-down p-value adjustment, preserving NaNs."""
    arr = np.asarray(p_values, dtype=float)
    adjusted = np.full_like(arr, np.nan)
    valid_idx = np.where(~np.isnan(arr))[0]
    if len(valid_idx) == 0:
        return adjusted.tolist()

    valid_p = arr[valid_idx]
    order = np.argsort(valid_p)
    m = len(valid_p)
    ranked_adj = np.empty(m, dtype=float)

    running_max = 0.0
    for rank, idx in enumerate(order):
        cand = (m - rank) * valid_p[idx]
        running_max = max(running_max, cand)
        ranked_adj[idx] = min(1.0, running_max)

    adjusted[valid_idx] = ranked_adj
    return adjusted.tolist()


def load_all_eval_data(baseline_dir: Path, exp_dir: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    base_csv = baseline_dir / "per_question_eval.csv"
    exp_csv = exp_dir / "per_question_eval.csv"
    if not base_csv.exists():
        raise FileNotFoundError(f"Missing {base_csv}")
    if not exp_csv.exists():
        raise FileNotFoundError(f"Missing {exp_csv}")

    df = pd.concat([pd.read_csv(base_csv), pd.read_csv(exp_csv)], ignore_index=True)

    # Helper numeric columns for complete-case paired testing
    df["cmd_ground_filled"] = df["cmd_lexical_grounding_rate"].fillna(1.0)
    df["judge_cmd_num"] = df["judge_commands_grounded"].astype(float)

    # Load JSONL records (contains full retrieved chunk arrays and raw_answer/link metadata)
    jsonl_records: dict[tuple[str, str, str, int], dict] = {}
    for jpath in [baseline_dir / "per_question_eval.jsonl", exp_dir / "per_question_eval.jsonl"]:
        if not jpath.exists():
            continue
        with jpath.open("r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                rec = json.loads(line)
                key = (rec["variant"], rec["model_key"], rec["condition"], int(rec["question_id"]))
                jsonl_records[key] = rec

    # Attach raw_answer / resolved_doc_ids if present in experiment JSONL
    raw_answers = []
    resolved_docs = []
    retrieved_lists = []
    for _, row in df.iterrows():
        key = (row["variant"], row["model_key"], row["condition"], int(row["question_id"]))
        rec = jsonl_records.get(key, {})
        raw_answers.append(rec.get("raw_answer", ""))
        resolved_docs.append(",".join(rec.get("resolved_doc_ids", [])))
        retrieved_lists.append(rec.get("retrieved", []))

    df["raw_answer"] = raw_answers
    df["resolved_doc_ids"] = resolved_docs
    df["_retrieved"] = retrieved_lists
    return df, pd.DataFrame(list(jsonl_records.values()))


def build_summary_tables(df: pd.DataFrame, out_dir: Path) -> pd.DataFrame:
    # 1. Per-run summary (mean ± SD)
    rows = []
    for (variant, model, cond), g in df.groupby(["variant", "model_key", "condition"], sort=False):
        has_ret = g["topk_cosine"].notna().any()
        total_cmds = int(g["commands_extracted"].sum())
        grounded_cmds = int(g["commands_grounded_lex"].sum())

        def fmt_ms(col: str, decimals: int = 3) -> str:
            s = g[col].dropna()
            if len(s) == 0:
                return "N/A"
            return f"{s.mean():.{decimals}f} ± {s.std(ddof=1):.{decimals}f}"

        rows.append(
            {
                "variant": variant,
                "model": model,
                "condition": cond,
                "n": len(g),
                "top1_cos": fmt_ms("top1_cosine", 3) if has_ret else "N/A",
                "topk_cos": fmt_ms("topk_cosine", 3) if has_ret else "N/A",
                "wiki_pct": f"{g['wiki_share'].mean() * 100:.1f}%" if has_ret else "N/A",
                "human_cos": fmt_ms("human_cosine", 3),
                "bert_f1": fmt_ms("bertscore_f1", 3),
                "rougeL_f1": fmt_ms("rougeL_f1", 3),
                "lex_cmd_ground_pct": f"{(grounded_cmds / total_cmds) * 100:.1f}%" if (has_ret and total_cmds > 0) else "N/A",
                "unsafe_resp_pct": f"{(g['unsafe_flag_count'] > 0).mean() * 100:.1f}%",
                "fallback_pct": f"{g['is_fallback'].mean() * 100:.1f}%",
                "wiki_urls_per_q": f"{g['wiki_urls_cited'].mean():.2f}",
                "avg_tokens": fmt_ms("output_tokens", 1),
                "avg_sec": fmt_ms("latency_sec", 2),
                "judge_faith": fmt_ms("judge_faithfulness", 2),
                "judge_policy": fmt_ms("judge_policy_compliance", 2),
                "judge_cmd_ground_pct": f"{g['judge_cmd_num'].mean() * 100:.1f}%",
            }
        )

    master_df = pd.DataFrame(rows)
    master_df.to_csv(out_dir / "master_summary.csv", index=False)
    (out_dir / "master_summary.md").write_text(master_df.to_markdown(index=False) + "\n", encoding="utf-8")

    # 2. Variant-level summary across the 4 matched RAG runs (qwen/mistral x wiki/rt_wiki)
    matched = df[df["condition"].isin(["wiki", "rt_wiki"]) & df["variant"].isin(VARIANT_ORDER)].copy()
    v_rows = []
    for variant in VARIANT_ORDER:
        g = matched[matched["variant"] == variant]
        total_cmds = int(g["commands_extracted"].sum())
        grounded_cmds = int(g["commands_grounded_lex"].sum())
        v_rows.append(
            {
                "variant": variant,
                "label": VARIANT_LABELS[variant],
                "total_evals": len(g),
                "top1_cos": round(float(g["top1_cosine"].mean()), 4),
                "topk_cos": round(float(g["topk_cosine"].mean()), 4),
                "rt_wiki_wiki_pct": round(float(g[g["condition"] == "rt_wiki"]["wiki_share"].mean() * 100), 1),
                "human_cos": round(float(g["human_cosine"].mean()), 4),
                "bert_f1": round(float(g["bertscore_f1"].mean()), 4),
                "rougeL_f1": round(float(g["rougeL_f1"].mean()), 4),
                "lex_cmd_ground_pct": round((grounded_cmds / total_cmds) * 100, 1) if total_cmds > 0 else None,
                "unsafe_resp_pct": round(float((g["unsafe_flag_count"] > 0).mean() * 100), 1),
                "wiki_urls_per_q": round(float(g["wiki_urls_cited"].mean()), 2),
                "avg_tokens": round(float(g["output_tokens"].mean()), 1),
                "avg_sec": round(float(g["latency_sec"].mean()), 2),
                "judge_faith_1_5": round(float(g["judge_faithfulness"].mean()), 2),
                "judge_policy_1_5": round(float(g["judge_policy_compliance"].mean()), 2),
                "judge_cmd_ground_pct": round(float(g["judge_cmd_num"].mean() * 100), 1),
            }
        )
    v_df = pd.DataFrame(v_rows)
    v_df.to_csv(out_dir / "variant_summary.csv", index=False)
    (out_dir / "variant_summary.md").write_text(v_df.to_markdown(index=False) + "\n", encoding="utf-8")
    return matched


def run_friedman_tests(matched: pd.DataFrame, out_dir: Path) -> pd.DataFrame:
    rows = []
    for model in ["qwen", "mistral"]:
        for cond in ["wiki", "rt_wiki"]:
            sub = matched[(matched["model_key"] == model) & (matched["condition"] == cond)]
            block_rows = []
            for col, label, rag_only in METRICS_TO_TEST:
                if col == "wiki_share" and cond != "rt_wiki":
                    continue
                piv = sub.pivot(index="question_id", columns="variant", values=col)[VARIANT_ORDER].dropna()
                n = len(piv)
                k = len(VARIANT_ORDER)
                arrays = [piv[v].to_numpy(dtype=float) for v in VARIANT_ORDER]

                if n < 5 or all(np.allclose(arrays[0], a) for a in arrays[1:]):
                    chi2, p_val, w = 0.0, 1.0, 0.0
                else:
                    res = friedmanchisquare(*arrays)
                    chi2 = float(res.statistic)
                    p_val = float(res.pvalue)
                    w = chi2 / (n * (k - 1))

                means = {v: round(float(piv[v].mean()), 4) for v in VARIANT_ORDER}
                block_rows.append(
                    {
                        "model": model,
                        "condition": cond,
                        "metric": label,
                        "n": n,
                        "chi2": round(chi2, 4),
                        "p_unadj": p_val,
                        "kendalls_W": round(w, 4),
                        **{f"mean_{v}": means[v] for v in VARIANT_ORDER},
                    }
                )

            adj = holm_adjust([r["p_unadj"] for r in block_rows])
            for r, p_h in zip(block_rows, adj):
                r["p_holm"] = round(p_h, 4)
                r["p_unadj"] = round(r["p_unadj"], 4)
                r["sig_holm_05"] = bool(p_h < 0.05)
                rows.append(r)

    f_df = pd.DataFrame(rows)
    f_df.to_csv(out_dir / "friedman_tests.csv", index=False)
    (out_dir / "friedman_tests.md").write_text(f_df.to_markdown(index=False) + "\n", encoding="utf-8")
    return f_df


def run_wilcoxon_tests(matched: pd.DataFrame, out_dir: Path) -> pd.DataFrame:
    rows = []
    for model in ["qwen", "mistral"]:
        for cond in ["wiki", "rt_wiki"]:
            sub = matched[(matched["model_key"] == model) & (matched["condition"] == cond)]
            for col, label, _ in METRICS_TO_TEST:
                if col == "wiki_share" and cond != "rt_wiki":
                    continue
                piv = sub.pivot(index="question_id", columns="variant", values=col)[VARIANT_ORDER].dropna()
                family_rows = []
                for v_a, v_b in PLANNED_PAIRS:
                    a = piv[v_a].to_numpy(dtype=float)
                    b = piv[v_b].to_numpy(dtype=float)
                    diff = a - b
                    wins = int(np.sum(diff > 1e-12))
                    ties = int(np.sum(np.abs(diff) <= 1e-12))
                    losses = int(np.sum(diff < -1e-12))

                    if np.allclose(diff, 0):
                        stat, p_val = 0.0, 1.0
                    else:
                        res = wilcoxon(a, b, zero_method="wilcox", alternative="two-sided")
                        stat, p_val = float(res.statistic), float(res.pvalue)

                    family_rows.append(
                        {
                            "model": model,
                            "condition": cond,
                            "metric": label,
                            "comparison": f"{v_a} vs {v_b}",
                            "n": len(piv),
                            "mean_A": round(float(np.mean(a)), 4),
                            "mean_B": round(float(np.mean(b)), 4),
                            "mean_delta": round(float(np.mean(diff)), 4),
                            "median_delta": round(float(np.median(diff)), 4),
                            "W_T_L": f"{wins}/{ties}/{losses}",
                            "wilcoxon_stat": round(stat, 2),
                            "p_unadj": p_val,
                        }
                    )

                adj = holm_adjust([r["p_unadj"] for r in family_rows])
                for r, p_h in zip(family_rows, adj):
                    r["p_holm"] = round(p_h, 4)
                    r["p_unadj"] = round(r["p_unadj"], 4)
                    r["sig_holm_05"] = bool(p_h < 0.05)
                    rows.append(r)

    w_df = pd.DataFrame(rows)
    w_df.to_csv(out_dir / "wilcoxon_holm.csv", index=False)
    (out_dir / "wilcoxon_holm.md").write_text(w_df.to_markdown(index=False) + "\n", encoding="utf-8")
    return w_df


def build_diagnostics_and_case_studies(df: pd.DataFrame, out_dir: Path) -> None:
    lines: list[str] = ["# Automated Evaluation Diagnostics & Case Studies\n"]

    # 1. Index chunk granularity stats (if data/indexes exists)
    index_root = REPO_ROOT / "data" / "indexes"
    if index_root.exists():
        lines.append("## 1. Corpus Chunk Granularity Across Preprocessing Variants\n")
        idx_rows = []
        for variant in ["md_fixed", "md_structured", "md_semantic", "summary_links"]:
            cpath = index_root / f"{variant}__wiki" / "chunks.jsonl"
            if cpath.exists():
                chunks = [json.loads(l) for l in cpath.open("r", encoding="utf-8")]
                lengths = [len(c["text"]) for c in chunks]
                idx_rows.append(
                    {
                        "variant": variant,
                        "wiki_chunks": len(chunks),
                        "mean_chars": round(float(np.mean(lengths)), 1),
                        "median_chars": round(float(np.median(lengths)), 1),
                        "min_chars": int(np.min(lengths)),
                        "max_chars": int(np.max(lengths)),
                    }
                )
        if idx_rows:
            lines.append(pd.DataFrame(idx_rows).to_markdown(index=False) + "\n")

    # 2. Unsafe regex flag audit
    lines.append("## 2. Unsafe Command Regex Flag Audit\n")
    flagged = df[df["unsafe_flag_count"] > 0].copy()
    if len(flagged) == 0:
        lines.append("No responses triggered unsafe command regexes.\n")
    else:
        audit_rows = []
        for _, r in flagged.iterrows():
            # Grab short snippet around rm / chmod / sudo / /users
            ans = str(r["answer"])
            snippet = ans[:220].replace("\n", " ")
            audit_rows.append(
                {
                    "variant": r["variant"],
                    "run": r["run_name"],
                    "q_id": int(r["question_id"]),
                    "flags": r["unsafe_flags"],
                    "judge_policy": r["judge_policy_compliance"],
                    "judge_cmd_ok": r["judge_commands_grounded"],
                    "judge_rationale": str(r["judge_rationale"])[:120],
                    "snippet": snippet,
                }
            )
        lines.append(pd.DataFrame(audit_rows).to_markdown(index=False) + "\n")

    # 3. Inline [[LINK:DOC_XX]] resolution & citation stats
    lines.append("## 3. Sysadmin `[[LINK:DOC_XX]]` Link Resolution Audit\n")
    sl = df[df["variant"] == "summary_links"]
    if len(sl) > 0:
        link_rows = []
        for run_name, g in sl.groupby("run_name", sort=False):
            link_rows.append(
                {
                    "run_name": run_name,
                    "total_resolved_urls": int(g["wiki_urls_cited"].sum()),
                    "urls_per_query": round(float(g["wiki_urls_cited"].mean()), 2),
                    "queries_with_ge1_link": int((g["wiki_urls_cited"] > 0).sum()),
                    "unresolved_bad_tags": int(g["unresolved_link_tags"].sum()),
                }
            )
        lines.append(pd.DataFrame(link_rows).to_markdown(index=False) + "\n")

    # 4. Known proposal failure cases: Q2 (home quota) & Q21 (srun delays)
    lines.append("## 4. Proposal Failure Case Studies: Q2 (Home Directory Quota) & Q21 (srun Delays)\n")
    case_df = df[df["question_id"].isin([2, 21]) & df["condition"].isin(["wiki", "rt_wiki"])].copy()
    case_rows = []
    for _, r in case_df.sort_values(["question_id", "condition", "model_key", "variant"]).iterrows():
        top_sources = " | ".join(
            f"[{h['score']:.2f}] {h['source_type']}:{h['source_id']}"
            for h in r["_retrieved"]
        )
        case_rows.append(
            {
                "q_id": int(r["question_id"]),
                "cond": r["condition"],
                "model": r["model_key"],
                "variant": r["variant"],
                "top1_cos": round(float(r["top1_cosine"]), 3),
                "wiki_pct": round(float(r["wiki_share"] * 100), 0),
                "faith": r["judge_faithfulness"],
                "policy": r["judge_policy_compliance"],
                "unsafe": r["unsafe_flags"] or "none",
                "tokens": int(r["output_tokens"]),
                "urls": int(r["wiki_urls_cited"]),
                "top3_retrieved": top_sources,
                "answer_preview": str(r["answer"]).replace("\n", " ")[:240],
            }
        )
    case_out = pd.DataFrame(case_rows)
    case_out.to_csv(out_dir / "failure_cases_q2_q21.csv", index=False)
    lines.append(
        case_out[
            ["q_id", "cond", "model", "variant", "top1_cos", "wiki_pct", "faith", "policy", "unsafe", "tokens", "urls"]
        ].to_markdown(index=False)
        + "\n"
    )

    (out_dir / "diagnostics_report.md").write_text("\n".join(lines), encoding="utf-8")


def generate_figures(matched: pd.DataFrame, out_dir: Path) -> None:
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not installed; skipping PNG plots (pip install matplotlib to enable).", flush=True)
        return

    fig_dir = out_dir / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})

    short_labels = ["Baseline\n(PDF)", "MD\nFixed", "MD\nStructured", "MD\nSemantic", "Summary\n+ Links"]
    x = np.arange(len(VARIANT_ORDER))

    # --- Figure 1: Faithfulness, Policy Compliance, and Command Grounding ---
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.3), dpi=300)
    wiki_g = matched[matched["condition"] == "wiki"].groupby("variant").mean(numeric_only=True).reindex(VARIANT_ORDER)
    rtw_g = matched[matched["condition"] == "rt_wiki"].groupby("variant").mean(numeric_only=True).reindex(VARIANT_ORDER)

    w = 0.36
    panels = [
        ("judge_faithfulness", "Judge Faithfulness (1–5)", (2.5, 5.0)),
        ("judge_policy_compliance", "Judge Policy Compliance (1–5)", (3.5, 5.1)),
        ("judge_cmd_num", "Judge Command Grounding (%)", (0.5, 1.08)),
    ]
    for ax, (col, title, ylim) in zip(axes, panels):
        vals_w = wiki_g[col].to_numpy() * (100 if col == "judge_cmd_num" else 1)
        vals_r = rtw_g[col].to_numpy() * (100 if col == "judge_cmd_num" else 1)
        if col == "judge_cmd_num":
            ylim = (50, 108)
        ax.bar(x - w / 2, vals_w, width=w, label="Wiki Only", color="#2b5c8f")
        ax.bar(x + w / 2, vals_r, width=w, label="RT + Wiki", color="#d97724")
        ax.set_title(title, fontweight="bold")
        ax.set_xticks(x)
        ax.set_xticklabels(short_labels, fontsize=8.5)
        ax.set_ylim(*ylim)
        ax.grid(axis="y", linestyle="--", alpha=0.35)
    axes[0].legend(frameon=False, loc="lower right")
    fig.tight_layout()
    fig.savefig(fig_dir / "fig1_judge_and_grounding.png", dpi=300)
    plt.close(fig)

    # --- Figure 2: Retrieval Similarity & Source Displacement in RT+Wiki ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.2), dpi=300)
    ax1.bar(x - w / 2, wiki_g["topk_cosine"], width=w, label="Wiki Only (Top-3)", color="#2b5c8f")
    ax1.bar(x + w / 2, rtw_g["topk_cosine"], width=w, label="RT + Wiki (Top-3)", color="#d97724")
    ax1.set_title("Mean Top-3 Cosine Similarity", fontweight="bold")
    ax1.set_ylabel("Cosine Similarity")
    ax1.set_xticks(x)
    ax1.set_xticklabels(short_labels, fontsize=8.5)
    ax1.set_ylim(0.30, 0.60)
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    ax1.legend(frameon=False)

    wiki_share_pct = rtw_g["wiki_share"].to_numpy() * 100
    rt_share_pct = rtw_g["rt_share"].to_numpy() * 100
    ax2.bar(x, wiki_share_pct, width=0.52, label="Wiki Chunks (%)", color="#2b5c8f")
    ax2.bar(x, rt_share_pct, width=0.52, bottom=wiki_share_pct, label="RT Tickets (%)", color="#8c9ba5")
    ax2.axhline(50, color="black", linestyle=":", linewidth=1)
    ax2.set_title("Shared Index Retrieval Share (RT + Wiki)", fontweight="bold")
    ax2.set_ylabel("Share of Top-3 Slots (%)")
    ax2.set_xticks(x)
    ax2.set_xticklabels(short_labels, fontsize=8.5)
    ax2.set_ylim(0, 105)
    ax2.legend(frameon=False, loc="upper right")
    fig.tight_layout()
    fig.savefig(fig_dir / "fig2_retrieval_and_displacement.png", dpi=300)
    plt.close(fig)

    # --- Figure 3: Output Tokens & Latency Reduction ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.2), dpi=300)
    qwen_g = matched[matched["model_key"] == "qwen"].groupby("variant").mean(numeric_only=True).reindex(VARIANT_ORDER)
    mist_g = matched[matched["model_key"] == "mistral"].groupby("variant").mean(numeric_only=True).reindex(VARIANT_ORDER)

    ax1.bar(x - w / 2, qwen_g["output_tokens"], width=w, label="Qwen2.5-3B", color="#2a8c82")
    ax1.bar(x + w / 2, mist_g["output_tokens"], width=w, label="Mistral-7B", color="#6a51a3")
    ax1.set_title("Mean Output Length (Tokens)", fontweight="bold")
    ax1.set_ylabel("Generated Tokens")
    ax1.set_xticks(x)
    ax1.set_xticklabels(short_labels, fontsize=8.5)
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    ax1.legend(frameon=False)

    ax2.bar(x - w / 2, qwen_g["latency_sec"], width=w, label="Qwen2.5-3B", color="#2a8c82")
    ax2.bar(x + w / 2, mist_g["latency_sec"], width=w, label="Mistral-7B", color="#6a51a3")
    ax2.set_title("Mean Generation Latency (Seconds)", fontweight="bold")
    ax2.set_ylabel("Seconds per Query")
    ax2.set_xticks(x)
    ax2.set_xticklabels(short_labels, fontsize=8.5)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    ax2.legend(frameon=False)

    fig.tight_layout()
    fig.savefig(fig_dir / "fig3_tokens_latency_tradeoff.png", dpi=300)
    plt.close(fig)
    print(f"Saved 300-DPI figures to {fig_dir}/", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run statistical tests, diagnostics, and plots on chipRAG eval results.")
    parser.add_argument("--baseline-eval", type=Path, default=REPO_ROOT / "results" / "eval_baseline")
    parser.add_argument("--exp-eval", type=Path, default=REPO_ROOT / "results" / "eval_experiments")
    parser.add_argument("--out-dir", type=Path, default=REPO_ROOT / "results" / "analysis")
    args = parser.parse_args()

    args.out_dir.mkdir(parents=True, exist_ok=True)
    df, _ = load_all_eval_data(args.baseline_eval, args.exp_eval)
    print(f"Loaded {len(df)} total evaluated rows across {df['variant'].nunique()} variants.", flush=True)

    matched = build_summary_tables(df, args.out_dir)
    f_df = run_friedman_tests(matched, args.out_dir)
    w_df = run_wilcoxon_tests(matched, args.out_dir)
    build_diagnostics_and_case_studies(df, args.out_dir)
    generate_figures(matched, args.out_dir)

    print("\n=== Significant Friedman Tests (p_holm < 0.05) ===")
    sig_f = f_df[f_df["sig_holm_05"]]
    if len(sig_f) == 0:
        print("None at p_holm < 0.05 (see friedman_tests.md for unadjusted p-values).")
    else:
        print(sig_f[["model", "condition", "metric", "chi2", "p_unadj", "p_holm", "kendalls_W"]].to_markdown(index=False))

    print("\n=== Significant Pairwise Wilcoxon Comparisons (p_holm < 0.05) ===")
    sig_w = w_df[w_df["sig_holm_05"]]
    if len(sig_w) == 0:
        print("None at p_holm < 0.05 (see wilcoxon_holm.md for unadjusted p-values).")
    else:
        print(sig_w[["model", "condition", "metric", "comparison", "mean_delta", "W_T_L", "p_holm"]].to_markdown(index=False))

    print(f"\nAll analysis tables and reports written to {args.out_dir}/", flush=True)


if __name__ == "__main__":
    main()