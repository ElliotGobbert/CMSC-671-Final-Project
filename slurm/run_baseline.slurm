#!/bin/bash
#SBATCH --job-name=chiprag_baseline
#SBATCH --output=./logs/baseline_%j.out
#SBATCH --error=./logs/baseline_%j.err
#SBATCH --cluster=chip-gpu
#SBATCH --account=pi_doit
#SBATCH --partition=gpu
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --gres=gpu:1
#SBATCH --mem=32G
#SBATCH --time=02:00:00

# Submit from the repo root: sbatch slurm/run_baseline.slurm
# (logs/ must exist; it is tracked via logs/.gitkeep)

set -euo pipefail
cd "$SLURM_SUBMIT_DIR"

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
