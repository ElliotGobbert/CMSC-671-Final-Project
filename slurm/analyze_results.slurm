#!/bin/bash
#SBATCH --job-name=chiprag_stats
#SBATCH --output=/umbc/rs/pi_doit/users/elliotg2/CMSC-671-Final-Project/logs/stats_%j.out
#SBATCH --error=/umbc/rs/pi_doit/users/elliotg2/CMSC-671-Final-Project/logs/stats_%j.err
#SBATCH --cluster=chip-cpu
#SBATCH --account=pi_doit
#SBATCH --partition=support
#SBATCH --qos=support
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=2
#SBATCH --mem=8G
#SBATCH --time=00:10:00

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

module load Python/3.12.3-GCCcore-13.3.0
source /umbc/rs/pi_doit/users/elliotg2/chiprag_venv/bin/activate

pip install -q matplotlib

python -u scripts/analyze_results.py \
  --baseline-eval results/eval_baseline \
  --exp-eval results/eval_experiments \
  --out-dir results/analysis