#!/bin/bash
#SBATCH --job-name=chiprag_eval_exp
#SBATCH --output=/umbc/rs/pi_doit/users/elliotg2/CMSC-671-Final-Project/logs/eval_exp_%j.out
#SBATCH --error=/umbc/rs/pi_doit/users/elliotg2/CMSC-671-Final-Project/logs/eval_exp_%j.err
#SBATCH --cluster=chip-gpu
#SBATCH --account=pi_doit
#SBATCH --partition=gpu
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --gres=gpu:1
#SBATCH --mem=40G
#SBATCH --time=02:00:00

set -euo pipefail

REPO_ROOT="$SLURM_SUBMIT_DIR"
while [ ! -f "$REPO_ROOT/requirements.txt" ] && [ "$REPO_ROOT" != "/" ]; do
  REPO_ROOT="$(dirname "$REPO_ROOT")"
done
if [ ! -f "$REPO_ROOT/requirements.txt" ]; then
  echo "ERROR: could not locate repo root from $SLURM_SUBMIT_DIR" >&2
  exit 1
fi
cd "$REPO_ROOT"
echo "Repo root: $REPO_ROOT"

module load Python/3.12.3-GCCcore-13.3.0

WORK_DIR="/umbc/rs/pi_doit/users/elliotg2"
export HF_HOME="${WORK_DIR}/.cache/huggingface"
export TORCH_HOME="${WORK_DIR}/.cache/torch"
export TOKENIZERS_PARALLELISM=false

source "${WORK_DIR}/chiprag_venv/bin/activate"

python -u scripts/evaluate_runs.py \
  --inputs results/md_fixed results/md_structured results/md_semantic results/summary_links \
  --out-dir results/eval_experiments \
  --run-judge \
  --judge-model Qwen/Qwen2.5-32B-Instruct

# Combine baseline + new experiment summaries into one unified table
python -c '
import pandas as pd
base = pd.read_csv("results/eval_baseline/summary_metrics.csv")
exp = pd.read_csv("results/eval_experiments/summary_metrics.csv")
combined = pd.concat([base, exp], ignore_index=True)
combined.to_csv("results/eval_all_summary.csv", index=False)
open("results/eval_all_summary.md", "w").write(combined.to_markdown(index=False) + "\n")
print("\n=== COMBINED SUMMARY (Baseline + New Variants) ===")
print(combined.to_markdown(index=False))
'