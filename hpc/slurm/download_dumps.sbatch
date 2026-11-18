#!/bin/bash
# Download / re-check the dumps. Submit with: sbatch slurm/download_dumps.sbatch

#SBATCH --job-name=discogs_download
#SBATCH --partition=cores_any
#SBATCH --nodes=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=2G
#SBATCH --time=1-00:00:00
#SBATCH --output=logs/download_%j.out
#SBATCH --error=logs/download_%j.err

set -e
set -x

if [ -z "$SLURM_JOB_ID" ]; then
    echo "Not inside a Slurm job. Use sbatch."
    exit 1
fi
cd "$SLURM_SUBMIT_DIR"
echo "Running on $(hostname)"

export TMPDIR=$HOME/tmp
export TMP_DIR=$HOME/tmp
export TMP=$HOME/tmp
export TEMP=$HOME/tmp
export PYTHONNOUSERSITE=1

module load Miniconda3/25.5.1-1
module load GCCcore/13.3.0
CONDA_ROOT=/opt/itu/easybuild/software/Miniconda3/25.5.1-1
source "$CONDA_ROOT/etc/profile.d/conda.sh"
conda activate "$HOME/conda_envs/discogs"

# stop early if Discogs can't be reached
curl -sS -o /dev/null --max-time 30 -w "Discogs reachable, HTTP %{http_code}\n" https://data.discogs.com/

df -h "$HOME"
python3 -u src/download_dumps.py --verify
du -sh data/raw
