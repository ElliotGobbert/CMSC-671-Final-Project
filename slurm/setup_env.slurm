#!/bin/bash
#SBATCH --job-name=setup_chiprag_env
#SBATCH --output=/umbc/rs/pi_doit/users/elliotg2/CMSC-671-Final-Project/logs/setup_env_%j.out
#SBATCH --error=/umbc/rs/pi_doit/users/elliotg2/CMSC-671-Final-Project/logs/setup_env_%j.err
#SBATCH --cluster=chip-cpu
#SBATCH --account=pi_doit
#SBATCH --partition=support
#SBATCH --qos=support
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=16G
#SBATCH --time=00:20:00
## Uncomment one line below to pin a specific node if support has others:
##SBATCH --nodelist=c18-49
##SBATCH --nodelist=c18-50

# Can be submitted from the repo root (sbatch slurm/setup_env.slurm) or from
# inside slurm/ (sbatch setup_env.slurm). Slurm logs go to <repo>/logs/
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
VENV_DIR="${WORK_DIR}/chiprag_venv"

python -m venv "$VENV_DIR"
source "${VENV_DIR}/bin/activate"
pip install --upgrade pip
pip install -r requirements.txt

python scripts/prepare_benchmark.py
echo "Environment setup and benchmark JSON complete."
