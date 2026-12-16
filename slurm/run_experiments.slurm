#!/bin/bash
#SBATCH --job-name=chiprag_exp
#SBATCH --output=/umbc/rs/pi_doit/users/elliotg2/CMSC-671-Final-Project/logs/exp_%j.out
#SBATCH --error=/umbc/rs/pi_doit/users/elliotg2/CMSC-671-Final-Project/logs/exp_%j.err
#SBATCH --cluster=chip-gpu
#SBATCH --account=pi_doit
#SBATCH --partition=gpu
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --gres=gpu:1
#SBATCH --mem=40G
#SBATCH --time=02:30:00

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

# Step 1: Generate dense summaries for the 67 Confluence pages (skips automatically if cached)
python -u scripts/build_wiki_summaries.py \
  --wiki-dir data/wiki_markdown_export \
  --out-path data/processed/wiki_summaries.json \
  --model Qwen/Qwen2.5-32B-Instruct

# Step 2: Run all 4 new variants across qwen & mistral (wiki and rt_wiki)
python -u scripts/run_experiments.py \
  --benchmark data/benchmark_25.json \
  --rt-csv data/allDoitTickets_CLEANED.csv \
  --wiki-dir data/wiki_markdown_export \
  --summaries-json data/processed/wiki_summaries.json \
  --index-dir data/indexes \
  --results-root results \
  --variants md_fixed md_structured md_semantic summary_links \
  --conditions wiki rt_wiki