#!/bin/bash
# Build the conda environment. Submit with: sbatch slurm/setup_env.sbatch

#SBATCH --job-name=discogs_env
#SBATCH --partition=cores_any
#SBATCH --nodes=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=4G
#SBATCH --time=01:00:00
#SBATCH --output=logs/env_%j.out
#SBATCH --error=logs/env_%j.err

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
ENV_DIR=$HOME/conda_envs/discogs
export CONDA_PKGS_DIRS=$HOME/conda_cache
mkdir -p "$HOME/tmp" "$HOME/conda_cache" "$HOME/conda_envs"

if [ ! -f "$CONDA_ROOT/etc/profile.d/conda.sh" ]; then
    echo "conda not found at $CONDA_ROOT"
    exit 1
fi
if [ -d "$ENV_DIR" ]; then
    echo "$ENV_DIR already exists, not overwriting it"
    exit 1
fi

"$CONDA_ROOT/bin/conda" tos accept --override-channels --channel https://repo.anaconda.com/pkgs/main
"$CONDA_ROOT/bin/conda" tos accept --override-channels --channel https://repo.anaconda.com/pkgs/r
"$CONDA_ROOT/bin/conda" create -y -p "$ENV_DIR" python=3.12

source "$CONDA_ROOT/etc/profile.d/conda.sh"
conda activate "$HOME/conda_envs/discogs"
pip install -r requirements.txt

which python3
python3 -c "import lxml, pyarrow; print('OK lxml', lxml.__version__, '| pyarrow', pyarrow.__version__)"
