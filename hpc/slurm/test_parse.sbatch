#!/bin/bash
# Test: parse 1,000 releases of 2008. Submit with: sbatch slurm/test_parse.sbatch

#SBATCH --job-name=discogs_test
#SBATCH --partition=cores_any
#SBATCH --nodes=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=4G
#SBATCH --time=00:15:00
#SBATCH --output=logs/test_%j.out
#SBATCH --error=logs/test_%j.err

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

python3 src/parse_releases.py 20080309 --limit 1000
