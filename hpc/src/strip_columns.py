"""
Copy only the main columns of a full table, to save space.

    python3 src/strip_columns.py 20080309

Input : data/parsed_full/releases_full_<DATE>.parquet
Output: data/parsed_lite/releases_lite_<DATE>.parquet
Reads and writes in batches, so memory stays low for big tables.
"""

import argparse
import os

import pyarrow as pa
import pyarrow.parquet as pq

FULL_DIR = "data/parsed_full"
LITE_DIR = "data/parsed_lite"
KEEP = ["dump_date", "release_id", "title", "country", "year", "genres", "styles",
        "artists", "labels", "formats", "master_id", "n_tracks", "data_quality"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("date", help="dump date, e.g. 20080309")
    args = parser.parse_args()

    in_path = os.path.join(FULL_DIR, f"releases_full_{args.date}.parquet")
    out_path = os.path.join(LITE_DIR, f"releases_lite_{args.date}.parquet")
    os.makedirs(LITE_DIR, exist_ok=True)

    if not os.path.exists(in_path):
        raise SystemExit(f"{in_path} not found - did the full parse of {args.date} finish?")
    if os.path.exists(out_path):
        print(f"{out_path} already exists - delete it to make it again")
        return

    source = pq.ParquetFile(in_path)
    missing = [c for c in KEEP if c not in source.schema_arrow.names]
    if missing:
        raise SystemExit(f"Columns not in the full table: {missing}")
    keep = KEEP
    schema = pa.schema([source.schema_arrow.field(c) for c in keep])
    writer = pq.ParquetWriter(out_path + ".tmp", schema, compression="zstd")
    rows = 0
    for batch in source.iter_batches(batch_size=20_000, columns=keep):
        writer.write_table(pa.Table.from_batches([batch], schema=schema))
        rows += batch.num_rows
    writer.close()

    if rows != source.metadata.num_rows:
        raise SystemExit(f"Row count differs: {rows:,} written, {source.metadata.num_rows:,} in the full table")
    os.rename(out_path + ".tmp", out_path)
    mb = lambda p: os.path.getsize(p) / 1e6
    print(f"Done: {rows:,} rows, {len(keep)} columns -> {out_path} ({mb(in_path):.0f} MB -> {mb(out_path):.0f} MB)")


if __name__ == "__main__":
    main()
