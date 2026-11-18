import argparse
import gzip
import os
import time
import urllib.error
import urllib.request

DATES_FILE = "dump_dates.txt"
RAW_DIR = "data/raw"
URL = "https://data.discogs.com/?download=data%2F{year}%2F{file}"

WAIT_BETWEEN_FILES = 30
WAIT_IF_BLOCKED = 10 * 60
TRIES_PER_FILE = 3
CHUNK = 8 * 1024 * 1024


def download(url, part_path):
    already = os.path.getsize(part_path) if os.path.exists(part_path) else 0

    request = urllib.request.Request(url, headers={"User-Agent": "university-course-project"})
    if already:
        request.add_header("Range", f"bytes={already}-")

    with urllib.request.urlopen(request, timeout=60) as response:
        if already and response.status == 206:
            mode = "ab"
            print(f"  continuing from {already / 1e9:.2f} GB")
        else:
            mode = "wb"
            already = 0

        total = already + int(response.headers.get("Content-Length", 0))
        done = already
        last_print = 0

        with open(part_path, mode) as f:
            while True:
                chunk = response.read(CHUNK)
                if not chunk:
                    break
                f.write(chunk)
                done += len(chunk)
                if time.time() - last_print > 30:
                    print(f"  {done / 1e9:.2f} / {total / 1e9:.2f} GB")
                    last_print = time.time()


def is_complete(path):
    try:
        with gzip.open(path, "rb") as f:
            while f.read(CHUNK):
                pass
        return True
    except (OSError, EOFError):
        return False


def get_one_file(date, verify):
    filename = f"discogs_{date}_releases.xml.gz"
    final_path = os.path.join(RAW_DIR, filename)
    part_path = final_path + ".part"
    url = URL.format(year=date[:4], file=filename)

    if os.path.exists(final_path):
        if not verify:
            print(f"Already have {filename}")
            return True, "already had (not re-checked)", False
        print(f"Re-checking {filename} ...", flush=True)
        if is_complete(final_path):
            print(f"  OK: {filename}")
            return True, "already had, verified OK", False
        os.rename(final_path, final_path + ".corrupt")
        print(f"  BROKEN: renamed to {filename}.corrupt, downloading again")

    for attempt in range(1, TRIES_PER_FILE + 1):
        print(f"Downloading {filename} (try {attempt} of {TRIES_PER_FILE})", flush=True)
        try:
            download(url, part_path)
        except urllib.error.HTTPError as e:
            if e.code == 429:
                print(f"  Discogs says we're too fast. Waiting {WAIT_IF_BLOCKED // 60} minutes...")
                time.sleep(WAIT_IF_BLOCKED)
                continue
            print(f"  FAILED: server answered {e.code}")
            return False, f"FAILED (HTTP {e.code})", True
        except Exception as e:
            print(f"  connection problem: {e}. Waiting 1 minute, then continuing the file...")
            time.sleep(60)
            continue

        print("  checking the file is complete...", flush=True)
        if is_complete(part_path):
            os.rename(part_path, final_path)
            print(f"  Done: {filename}")
            return True, "downloaded, verified OK", True

        os.remove(part_path)
        print("  file was corrupt, deleted it; trying again")

    print(f"  GAVE UP on {filename} for now")
    return False, "NOT FINISHED (gave up for now)", True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify", action="store_true",
                        help="re-check files we already have (full gzip read)")
    args = parser.parse_args()

    if "SLURM_JOB_ID" not in os.environ:
        raise SystemExit("Not inside a Slurm job. Submit with: sbatch slurm/download_dumps.sbatch")

    os.makedirs(RAW_DIR, exist_ok=True)
    with open(DATES_FILE) as f:
        dates = [line.strip() for line in f if line.strip()]

    results = []
    for date in dates:
        ok, status, asked_discogs = get_one_file(date, args.verify)
        results.append((date, ok, status))
        if asked_discogs:
            time.sleep(WAIT_BETWEEN_FILES)

    print()
    print(f"{'date':<10} {'size':>9}  status")
    for date, ok, status in results:
        path = os.path.join(RAW_DIR, f"discogs_{date}_releases.xml.gz")
        size = f"{os.path.getsize(path) / 1e9:.2f} GB" if os.path.exists(path) else "-"
        print(f"{date:<10} {size:>9}  {status}")

    not_finished = [date for date, ok, _ in results if not ok]
    print()
    if not_finished:
        print("Not finished:", " ".join(not_finished))
        print("Submit the job again later - it continues where it stopped.")
        raise SystemExit(1)
    print(f"All {len(dates)} files downloaded and complete.")


if __name__ == "__main__":
    main()
