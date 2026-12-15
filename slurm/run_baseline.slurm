#!/bin/bash
#SBATCH --job-name=chiprag_baseline
#SBATCH --output=/umbc/rs/pi_doit/users/elliotg2/CMSC-671-Final-Project/logs/baseline_%j.out
#SBATCH --error=/umbc/rs/pi_doit/users/elliotg2/CMSC-671-Final-Project/logs/baseline_%j.err
#SBATCH --cluster=chip-gpu
#SBATCH --account=pi_doit
#SBATCH --partition=gpu
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --gres=gpu:1
#SBATCH --mem=32G
#SBATCH --time=02:00:00

# Can be submitted from the repo root (sbatch slurm/run_baseline.slurm) or from
# inside slurm/ (sbatch run_baseline.slurm). Slurm logs go to <repo>/logs/
# (tracked via logs/.gitkeep, so the directory always exists).

set -euo pipefail

# Walk up from the submit directory to the repo root (the dir with requirements.txt)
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

# Make sure data/benchmark_25.json exists
python scripts/prepare_benchmark.py

python -u scripts/run_baseline.py \
  --benchmark data/benchmark_25.json \
  --rt-csv data/allDoitTickets_CLEANED.csv \
  --wiki-pdf data/wiki_data.pdf \
  --out-dir results/baseline
