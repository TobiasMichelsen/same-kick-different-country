"""
Keep only the techno releases of one lite table, and count all releases.

    python3 src/filter_techno.py 20260101

Input : data/parsed_lite/releases_lite_<DATE>.parquet
Output: data/techno/techno_<DATE>.parquet   techno releases, all 13 columns
        data/techno/counts_<DATE>.csv       number of releases per country, year
                                            and electronic yes/no (for shares)

A release counts as techno if its styles contain the word "Techno"
"""

import argparse
import os

import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.csv as csv
import pyarrow.parquet as pq

LITE_DIR = "data/parsed_lite"
OUT_DIR = "data/techno"


def keep_techno(in_path, out_path):
    """Copy the rows whose styles contain 'Techno'. Returns (rows read, rows kept)."""
    source = pq.ParquetFile(in_path)
    schema = source.schema_arrow
    writer = pq.ParquetWriter(out_path, schema, compression="zstd")
    read = 0
    kept = 0

    for batch in source.iter_batches(batch_size=100_000):
        is_techno = pc.match_substring(batch.column("styles"), "Techno")
        techno = batch.filter(is_techno)
        writer.write_table(pa.Table.from_batches([techno], schema=schema))
        read += batch.num_rows
        kept += techno.num_rows

    writer.close()
    return read, kept


def count_releases(in_path, out_path):
    """Count all releases per country, year and electronic yes/no, and save as CSV."""
    table = pq.read_table(in_path, columns=["dump_date", "country", "year", "genres"])
    is_electronic = pc.match_substring(table.column("genres"), "Electronic")
    table = table.append_column("electronic", is_electronic)

    counts = table.group_by(["dump_date", "country", "year", "electronic"]).aggregate([("genres", "count")])
    counts = counts.select(["dump_date", "country", "year", "electronic", "genres_count"])
    counts = counts.rename_columns(["dump_date", "country", "year", "electronic", "n_releases"])
    counts = counts.sort_by([("country", "ascending"), ("year", "ascending")])

    csv.write_csv(counts, out_path)
    return counts.num_rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("date", help="dump date, e.g. 20260101")
    args = parser.parse_args()

    in_path = os.path.join(LITE_DIR, f"releases_lite_{args.date}.parquet")
    techno_path = os.path.join(OUT_DIR, f"techno_{args.date}.parquet")
    counts_path = os.path.join(OUT_DIR, f"counts_{args.date}.csv")
    os.makedirs(OUT_DIR, exist_ok=True)

    if not os.path.exists(in_path):
        raise SystemExit(f"{in_path} not found")
    if os.path.exists(techno_path) and os.path.exists(counts_path):
        print(f"{techno_path} and {counts_path} already exist - delete them to make them again")
        return

    read, kept = keep_techno(in_path, techno_path + ".tmp")
    os.rename(techno_path + ".tmp", techno_path)
    print(f"{args.date}: {kept:,} of {read:,} releases are techno ({kept / read:.1%})")

    n_groups = count_releases(in_path, counts_path + ".tmp")
    os.rename(counts_path + ".tmp", counts_path)
    print(f"{args.date}: counts saved, {n_groups:,} rows -> {counts_path}")


if __name__ == "__main__":
    main()
