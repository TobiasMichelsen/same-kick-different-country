#!/bin/bash
# Test the full parser: 1,000 releases of 2008. Submit with: sbatch slurm/FULL_test_parse.sbatch

#SBATCH --job-name=discogs_full_test
#SBATCH --partition=cores_any
#SBATCH --nodes=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=4G
#SBATCH --time=00:15:00
#SBATCH --output=logs/full_test_%j.out
#SBATCH --error=logs/full_test_%j.err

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

python3 src/FULL_parser.py 20080309 --limit 1000

# read the file back and show what's in it
python3 -c "
import pyarrow.parquet as pq
t = pq.read_table('data/parsed_full/releases_full_20080309_test.parquet')
print(t.num_rows, 'rows,', t.num_columns, 'columns')
row = t.slice(0, 1).to_pylist()[0]
for k, v in row.items():
    print(f'{k:<18}', (v[:120] + '...') if len(v) > 120 else v)
for c in ['notes', 'data_quality', 'tracklist_json', 'extraartists_json', 'other_json']:
    filled = sum(1 for v in t.column(c).to_pylist() if v)
    print(f'{c:<18} filled in {filled} of {t.num_rows}')
"
