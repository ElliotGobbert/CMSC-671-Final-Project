#!/bin/bash
#SBATCH --job-name=setup_chiprag_env
#SBATCH --output=./logs/setup_env_%j.out
#SBATCH --error=./logs/setup_env_%j.err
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

# Submit from the repo root: sbatch slurm/setup_env.slurm
# (logs/ must exist; it is tracked via logs/.gitkeep)

set -euo pipefail
cd "$SLURM_SUBMIT_DIR"

module load Python/3.12.3-GCCcore-13.3.0

WORK_DIR="/umbc/rs/pi_doit/users/elliotg2"
VENV_DIR="${WORK_DIR}/chiprag_venv"

python -m venv "$VENV_DIR"
source "${VENV_DIR}/bin/activate"
pip install --upgrade pip
pip install -r requirements.txt

python scripts/prepare_benchmark.py
echo "Environment setup and benchmark JSON complete."
