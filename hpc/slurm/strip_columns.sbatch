#!/bin/bash
# Copy the main columns of the full tables. Submit with:
#   sbatch --dependency=afterany:179754 slurm/strip_columns.sbatch

#SBATCH --job-name=discogs_strip
#SBATCH --partition=cores_any
#SBATCH --array=1-19%10
#SBATCH --nodes=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=4G
#SBATCH --time=02:00:00
#SBATCH --output=logs/strip_%A_%a.out
#SBATCH --error=logs/strip_%A_%a.err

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

DATE=$(sed -n "${SLURM_ARRAY_TASK_ID}p" dump_dates.txt)
echo "Stripping $DATE"
python3 src/strip_columns.py "$DATE"
