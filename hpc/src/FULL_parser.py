"""
Full parser: same as parse_releases.py, but keeps every field of each release.

    python3 src/FULL_parser.py 20080309
    python3 src/FULL_parser.py 20080309 --limit 1000

Input : data/raw/discogs_<DATE>_releases.xml.gz
Output: data/parsed_full/releases_full_<DATE>.parquet

"""

import argparse
import json
import os
import time

import pyarrow as pa
import pyarrow.parquet as pq

try:
    from parse_releases import COLUMNS as BASE_COLUMNS, RAW_DIR, read_releases, release_to_row, text
except ImportError:
    from src.parse_releases import COLUMNS as BASE_COLUMNS, RAW_DIR, read_releases, release_to_row, text

FULL_DIR = "data/parsed_full"
BATCH_SIZE = 20_000

JSON_FIELDS = ["artists", "extraartists", "labels", "formats", "tracklist",
               "identifiers", "videos", "companies", "series", "images"]
KNOWN_TAGS = set(JSON_FIELDS) | {"title", "country", "released", "notes", "data_quality",
                                 "genres", "styles", "master_id"}

COLUMNS = BASE_COLUMNS + ["status", "released", "notes", "data_quality", "master_is_main"] \
          + [f"{f}_json" for f in JSON_FIELDS] + ["other_json"]


def to_obj(el):
    """XML element -> plain text, or a dict of attributes, text and child lists."""
    obj = dict(el.attrib)
    children = [c for c in el if isinstance(c.tag, str)]
    content = (el.text or "").strip()
    if not children and not obj:
        return content
    if content:
        obj["#text"] = content
    for child in children:
        obj.setdefault(child.tag, []).append(to_obj(child))
    return obj


def to_json(value):
    return json.dumps(value, ensure_ascii=False) if value else ""


def full_row(release, date):
    row = release_to_row(release, date)
    row["status"] = release.get("status", "")
    row["released"] = text(release, "released")
    row["notes"] = text(release, "notes")
    row["data_quality"] = text(release, "data_quality")
    master = release.find("master_id")
    row["master_is_main"] = master.get("is_main_release", "") if master is not None else ""

    for field in JSON_FIELDS:
        items = [to_obj(c) for el in release.findall(field) for c in el if isinstance(c.tag, str)]
        row[f"{field}_json"] = to_json(items)

    other = {}
    extra_attrs = {k: v for k, v in release.attrib.items() if k not in ("id", "status")}
    if extra_attrs:
        other["@attributes"] = extra_attrs
    for child in release:
        if isinstance(child.tag, str) and child.tag not in KNOWN_TAGS:
            other.setdefault(child.tag, []).append(to_obj(child))
    row["other_json"] = to_json(other)
    return row


def to_table(rows, schema):
    return pa.table({c: [row[c] for row in rows] for c in COLUMNS}, schema=schema)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("date", help="dump date, e.g. 20080309")
    parser.add_argument("--limit", type=int, default=0, help="only parse this many (for testing)")
    args = parser.parse_args()

    in_path = os.path.join(RAW_DIR, f"discogs_{args.date}_releases.xml.gz")
    suffix = "_test" if args.limit else ""
    out_path = os.path.join(FULL_DIR, f"releases_full_{args.date}{suffix}.parquet")
    os.makedirs(FULL_DIR, exist_ok=True)

    if not os.path.exists(in_path):
        raise SystemExit(f"{in_path} not found - has it been downloaded yet?")
    if os.path.exists(out_path) and not args.limit:
        print(f"{out_path} already exists - delete it to parse again")
        return

    schema = pa.schema([(c, pa.string()) for c in COLUMNS])
    writer = pq.ParquetWriter(out_path + ".tmp", schema, compression="zstd")
    start = time.time()
    rows, count = [], 0

    for release in read_releases(in_path):
        rows.append(full_row(release, args.date))
        count += 1
        if len(rows) == BATCH_SIZE:
            writer.write_table(to_table(rows, schema))
            rows = []
            print(f"  {count:,} releases ({time.time() - start:.0f} s)", flush=True)
        if args.limit and count >= args.limit:
            break

    if rows:
        writer.write_table(to_table(rows, schema))
    writer.close()
    os.rename(out_path + ".tmp", out_path)

    print(f"Done: {count:,} releases -> {out_path} in {(time.time() - start) / 60:.1f} min")


if __name__ == "__main__":
    main()
