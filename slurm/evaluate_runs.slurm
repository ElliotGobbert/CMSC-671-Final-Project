#!/bin/bash
#SBATCH --job-name=chiprag_eval
#SBATCH --output=/umbc/rs/pi_doit/users/elliotg2/CMSC-671-Final-Project/logs/eval_%j.out
#SBATCH --error=/umbc/rs/pi_doit/users/elliotg2/CMSC-671-Final-Project/logs/eval_%j.err
#SBATCH --cluster=chip-gpu
#SBATCH --account=pi_doit
#SBATCH --partition=gpu
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --gres=gpu:1
#SBATCH --mem=40G
#SBATCH --time=01:30:00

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

# Install any newly added packages (bitsandbytes, scipy) into existing venv
pip install -q -r requirements.txt

python -u scripts/evaluate_runs.py \
  --inputs results/baseline \
  --out-dir results/eval_baseline \
  --run-judge \
  --judge-model Qwen/Qwen2.5-32B-Instruct