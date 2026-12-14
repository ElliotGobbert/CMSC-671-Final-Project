#!/bin/bash
#SBATCH --job-name=chiprag_baseline
#SBATCH --output=./output/baseline_%j.out
#SBATCH --error=./output/baseline_%j.err
#SBATCH --cluster=chip-gpu
#SBATCH --account=pi_doit
#SBATCH --partition=gpu
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --gres=gpu:1
#SBATCH --mem=32G
#SBATCH --time=02:00:00

set -euo pipefail
cd "$SLURM_SUBMIT_DIR"

module load Python/3.12.3-GCCcore-13.3.0

WORK_DIR="/umbc/rs/pi_doit/users/elliotg2"
export HF_HOME="${WORK_DIR}/.cache/huggingface"
export TORCH_HOME="${WORK_DIR}/.cache/torch"
export TOKENIZERS_PARALLELISM=false

source "${WORK_DIR}/chiprag_venv/bin/activate"

# Make sure data/benchmark_25.json exists
python prepare_benchmark.py

# Update --wiki-pdf to wherever you placed the original wiki PDF
python -u run_baseline.py \
  --benchmark data/benchmark_25.json \
  --rt-csv allDoitTickets_CLEANED.csv \
  --wiki-pdf "faq-export.pdf" \
  --out-dir results/baseline