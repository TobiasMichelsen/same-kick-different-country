#!/bin/bash
# Show the start of three dumps to compare their XML format. Submit with: sbatch slurm/peek_dumps.sbatch

#SBATCH --job-name=discogs_peek
#SBATCH --partition=cores_any
#SBATCH --nodes=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=1G
#SBATCH --time=00:15:00
#SBATCH --output=logs/peek_%j.out
#SBATCH --error=logs/peek_%j.err

if [ -z "$SLURM_JOB_ID" ]; then
    echo "Not inside a Slurm job. Use sbatch."
    exit 1
fi
cd "$SLURM_SUBMIT_DIR"
export TMPDIR=$HOME/tmp

for d in 20080309 20090101 20260101; do
    f=data/raw/discogs_${d}_releases.xml.gz
    echo "=================== $d: first 4000 characters"
    zcat "$f" | head -c 4000
    echo
    echo "=================== $d: counts in the first 20 MB"
    echo -n "<?xml       : "; zcat "$f" | head -c 20000000 | grep -o "<?xml" | wc -l
    echo -n "<releases   : "; zcat "$f" | head -c 20000000 | grep -o "<releases" | wc -l
    echo -n "<release    : "; zcat "$f" | head -c 20000000 | grep -o "<release[ >]" | wc -l
    echo -n "<track>     : "; zcat "$f" | head -c 20000000 | grep -o "<track>" | wc -l
    echo -n "<tracklist> : "; zcat "$f" | head -c 20000000 | grep -o "<tracklist>" | wc -l
    echo
done
