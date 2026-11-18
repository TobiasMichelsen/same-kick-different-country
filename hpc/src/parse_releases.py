"""
STEP 2 - Turn one dump into a table.

Reads one Discogs releases dump and saves a table with one row per release.

    python3 src/parse_releases.py 20080309               # whole file
    python3 src/parse_releases.py 20080309 --limit 1000  # quick test

Input : data/raw/discogs_<DATE>_releases.xml.gz
Output: data/parsed/releases_<DATE>.parquet
        (a --limit test run saves releases_<DATE>_test.parquet instead,
         so it never gets in the way of the real run)

Normally you don't run this by hand: the Slurm job (slurm/parse_dumps.sbatch)
runs it once for every date in dump_dates.txt.

How it works: the XML is read one <release> at a time ("streaming") straight
from the .gz file, so memory stays low even for the 11 GB dumps.
Fields that can have several values (genres, styles, artists, ...) are
joined into one text cell with " | ", e.g. "Techno | Minimal".
"""

import argparse
import gzip
import os
import time

import pyarrow as pa
import pyarrow.parquet as pq
from lxml import etree

RAW_DIR = "data/raw"
PARSED_DIR = "data/parsed"
BATCH_SIZE = 50_000          # write to disk every 50,000 releases
SEP = " | "

COLUMNS = [
    "dump_date",      # which yearly snapshot the row comes from
    "release_id",
    "title",
    "country",        # country of RELEASE (not the artist's nationality)
    "year",
    "genres",         # broad, e.g. "Electronic"
    "styles",         # detailed, e.g. "Techno | Minimal"
    "artists",
    "labels",
    "formats",        # e.g. "Vinyl"
    "master_id",      # groups different versions of the same record
    "n_tracks",
]


def to_table(rows, schema):
    """Turn a list of row dicts into a pyarrow table (works on old pyarrow too)."""
    return pa.table({c: [row[c] for row in rows] for c in COLUMNS}, schema=schema)


def text(element, path):
    """Text inside the first matching tag, or '' if missing."""
    found = element.find(path)
    return found.text.strip() if found is not None and found.text else ""


def all_texts(element, path):
    """All texts for a tag, joined with ' | '."""
    return SEP.join(e.text.strip() for e in element.findall(path) if e.text)


def release_to_row(release, date):
    """Pick out the fields we need from one <release> element."""
    return {
        "dump_date": date,
        "release_id": release.get("id", ""),
        "title": text(release, "title"),
        "country": text(release, "country"),
        "year": text(release, "released")[:4],        # "1999-03-00" -> "1999"
        "genres": all_texts(release, "genres/genre"),
        "styles": all_texts(release, "styles/style"),
        "artists": all_texts(release, "artists/artist/name"),
        "labels": SEP.join(l.get("name", "") for l in release.findall("labels/label")),
        "formats": SEP.join(f.get("name", "") for f in release.findall("formats/format")),
        "master_id": text(release, "master_id"),
        "n_tracks": str(len(release.findall("tracklist/track"))),
    }


class WithRoot:
    """File-like wrapper: adds <releases>...</releases> to dumps without a root element (2008-2009)."""

    def __init__(self, f):
        self.f = f
        head = f.read(4096)
        if b"<releases" in head:
            self.prefix, self.suffix = head, b""
        elif head.lstrip().startswith(b"<?xml"):
            end = head.index(b"?>") + 2
            self.prefix, self.suffix = head[:end] + b"<releases>" + head[end:], b"</releases>"
        else:
            self.prefix, self.suffix = b"<releases>" + head, b"</releases>"

    def read(self, n=-1):
        if self.prefix:
            out, self.prefix = self.prefix, b""
            return out
        data = self.f.read(n)
        if data:
            return data
        out, self.suffix = self.suffix, b""
        return out


def read_releases(path):
    """Yield <release> elements one by one, freeing memory as we go."""
    with gzip.open(path, "rb") as f:
        # recover=True: skip broken characters found in some old dumps
        for _, release in etree.iterparse(WithRoot(f), tag="release", recover=True, huge_tree=True):
            yield release
            release.clear()
            while release.getprevious() is not None:
                del release.getparent()[0]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("date", help="dump date, e.g. 20080309")
    parser.add_argument("--limit", type=int, default=0, help="only parse this many (for testing)")
    args = parser.parse_args()

    in_path = os.path.join(RAW_DIR, f"discogs_{args.date}_releases.xml.gz")
    suffix = "_test" if args.limit else ""
    out_path = os.path.join(PARSED_DIR, f"releases_{args.date}{suffix}.parquet")
    os.makedirs(PARSED_DIR, exist_ok=True)

    if not os.path.exists(in_path):
        raise SystemExit(f"{in_path} not found - has it been downloaded yet?")
    if os.path.exists(out_path) and not args.limit:
        print(f"{out_path} already exists - delete it to parse again")
        return

    schema = pa.schema([(c, pa.string()) for c in COLUMNS])
    writer = pq.ParquetWriter(out_path + ".tmp", schema)   # .tmp until finished
    start = time.time()
    rows, count = [], 0

    for release in read_releases(in_path):
        rows.append(release_to_row(release, args.date))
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
    os.rename(out_path + ".tmp", out_path)                # only now is it "done"

    print(f"Done: {count:,} releases -> {out_path} in {(time.time() - start) / 60:.1f} min")


if __name__ == "__main__":
    main()
