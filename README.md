# Same Kick, Different Country

**How techno is labelled, discussed and searched.** Group project for the course
*Data in the Wild: Wrangling and Visualising Data* (Autumn 2026), IT University of Copenhagen.

Michaela Macejovská · Tobias Michelsen · Ivett Pribula

## Research questions

- **RQ1** How is "techno" defined in different countries, and does the way fans talk about
  and search for it match how releases are labelled on Discogs?
- **RQ2** How has techno changed in style and country of origin, and do fans' attitudes and
  searches follow the release record?

## Data sources

| Source | Shows | Period | Size |
|---|---|---|---|
| [Discogs](https://data.discogs.com/) data dumps | how releases are labelled | releases 1990–2025 (19 dumps, 2008–2026) | 541,384 techno releases in the 2026 dump |
| r/Techno via [Arctic Shift](https://arctic-shift.photon-reddit.com) | how fans talk | 2025-10-27 – 2026-10-26 | 8,854 posts; 800 annotated units |
| Google Trends (topic *Techno*) | what people search | 2025-10-26 – 2026-10-25 | Denmark, Germany, UK; 53 weeks |

## Repository layout

```
├── hpc/                    Discogs pipeline, run on the ITU cluster (Slurm)
│   ├── src/                download, parse, strip and filter the XML dumps
│   ├── slurm/              sbatch jobs that run the scripts above
│   ├── techno_releases/    output: techno releases per dump (parquet)
│   └── release_counts/     output: all releases per country/year per dump (csv)
├── src/
│   ├── 01_scraping/        r/Techno scraper (Arctic Shift client)
│   ├── 02_annotation/      sampling, annotation sheets, annotator tool, Claude prompt, final dataset
│   ├── 03_google_trends/   clean the Google Trends exports
│   └── check_techno.py     country name rules (real country / region / former state …)
├── annotations/            coding guide, annotator tool, human/Claude/gold sheets
├── data/
│   ├── raw/google_trends/  Google Trends CSV exports (other raw data is not committed)
│   └── processed/          cleaned datasets used by the notebooks
├── notebooks/
│   ├── discogs/            01–03 check and clean; 04 release years, 05 re-tagging, 06 national scenes
│   ├── reddit/             01 explore r/Techno, 02 Reddit vs Discogs
│   ├── google_trends/      01 explore Trends, 02 Trends vs Discogs
│   ├── annotation/         inter-annotator agreement and gold labels
│   └── combined/           the three sources side by side
├── report/figures/         make_figures.py: the report figures (the report itself is written in Overleaf)
├── presentation/           figures for the presentation
├── annotate.command / .bat start the annotator tool (Mac / Windows)
└── requirements.txt
```

## Setup

Python 3.12 was used.

```bash
python3 -m venv .venv
```

```bash
source .venv/bin/activate
```

```bash
pip install -r requirements.txt
```

Run every script from the repository root. Notebooks use paths relative to their own folder,
so start Jupyter from the root (`jupyter lab`) and open them from there.

## Pipeline

### 1. Discogs (`hpc/`)

The dumps are up to 11 GB of compressed XML each, so this part runs on a computing cluster (ITU
HPC, Slurm). Copy `hpc/` and `requirements.txt` to the cluster; `hpc/` is the working directory
for everything below. Two things are needed first:

- `dump_dates.txt`: the dump dates, one per line (`20080309`, `20090101`, …, `20260101`; 19 lines,
  the same dates as the files in `hpc/techno_releases/`). It is not committed.
- a `logs/` folder (`mkdir -p logs`): Slurm writes the job logs there and does not create it.

Then submit the jobs in this order, each after the previous one has finished:

```bash
sbatch slurm/setup_env.sbatch          # conda env in ~/conda_envs/discogs (Python 3.12 + requirements.txt)
sbatch slurm/download_dumps.sbatch     # dumps -> data/raw/
sbatch slurm/FULL_parse_dumps.sbatch   # XML -> data/parsed_full/, all fields
sbatch slurm/strip_columns.sbatch      # 13 main columns -> data/parsed_lite/
sbatch slurm/filter_techno.sbatch      # techno releases + counts -> data/techno/
```

The parse, strip and filter jobs are Slurm arrays (`--array=1-19`): task *N* handles line *N* of
`dump_dates.txt`. `test_parse.sbatch` and `FULL_test_parse.sbatch` parse the first 1,000 releases
of the 2008 dump as a quick check, and `peek_dumps.sbatch` prints the start of three dumps to
compare their XML. (`parse_dumps.sbatch` runs the older `parse_releases.py`, which keeps fewer
fields; the analysis uses the FULL parser.)

The scripts can also be run by hand for one dump:

| Script | Arguments |
|---|---|
| `src/download_dumps.py` | `--verify`: re-check files already downloaded (full gzip read). Only runs inside a Slurm job |
| `src/FULL_parser.py` | `date` (e.g. `20080309`); `--limit N`: parse only the first N releases, for testing |
| `src/parse_releases.py` | `date`; `--limit N` |
| `src/strip_columns.py` | `date` |
| `src/filter_techno.py` | `date` |

```bash
python3 src/FULL_parser.py 20080309 --limit 1000
```

The outputs of `filter_techno` (`data/techno/`) are committed in `hpc/techno_releases/` and `hpc/release_counts/`. From there, the
notebooks in `notebooks/discogs/` check and clean them:

- `01_check_counts` → `data/processed/counts_classified.csv` (every release count with a cleaned
  country, its kind and the release year) and `presentation/discogs/kind_shares_electronic.csv`
- `03_clean_techno` → `data/processed/techno_clean_2026.parquet` (the dataset used in the
  analysis) and `techno_clean_all.parquet` (every dump; too large to commit, so run this notebook
  first if you need it for `05_retagging_labels`)

### 2. Reddit (`src/01_scraping`, `src/02_annotation`)

```bash
python src/01_scraping/scraping_reddit.py --after 2025-10-27 --before 2026-10-27
```

writes the raw records to `data/raw/reddit/posts_<sub>_<after>_<before>.jsonl` and one row per
post to `data/processed/reddit_<sub>_posts.csv`. Options:

| Option | Default | Meaning |
|---|---|---|
| `--subreddit` | `Techno` | subreddit to "scrape" |
| `--after` | `2025-10-27` | first day (inclusive) |
| `--before` | `2026-10-27` | end day (exclusive) |
| `--refetch` | off | download again instead of reusing the cached raw file |

The annotation steps follow:

| Step | Script | Output |
|---|---|---|
| 1 | `01_sample_posts.py` – 50 Discussion posts in three strata, split between annotators | `annotations/sample_posts.csv` |
| 2 | `02_build_sheets.py` – each post plus its top 15 comments | `annotations/units.csv`, `annotations/sheets/` |
| 3 | `03_build_artist_list.py` – artist suggestions for the tool | `annotations/artists.js` |
| 4 | `04_serve_annotator.py` – local annotator tool (started by `annotate.command` / `annotate.bat`) | filled-in sheets |
| – | `notebooks/annotation/agreement.ipynb` – agreement and gold labels ([how the gold is made](annotations/gold/README.md)) | `annotations/gold/` |
| 5 | `05_build_claude_prompt.py` – few-shot prompt with the gold examples | `annotations/claude/claude_fewshot/` |
| 6 | `06_merge_claude_results.py` – Claude's answers into one sheet | `annotations/claude/claude.csv` |
| 7 | `07_build_analysis_dataset.py` – gold + human + Claude labels | `data/processed/reddit_annotations.csv` |

Run each step as `python src/02_annotation/<script>`. Steps 5–7 take no options. The defaults of
steps 1–3 are the settings used for the committed files:

| Script | Option | Default | Meaning |
|---|---|---|---|
| `01_sample_posts.py` | `--popular` | 20 | posts in the `popular` stratum (highest score) |
| | `--genre-talk` | 20 | posts in the `genre_talk` stratum (most commented genre posts) |
| | `--random` | 10 | posts in the `random` stratum |
| | `--min-comments` | 10 | only posts with at least this many comments |
| | `--per-subgenre` | 3 | at most this many `genre_talk` posts about the same subgenre |
| | `--annotators` | `annotator_1,annotator_2,annotator_3` | annotator names |
| | `--overlap` | 10 | posts every annotator codes |
| | `--per-annotator` | 5 | posts only one annotator codes |
| | `--seed` | 42 | random seed |
| `02_build_sheets.py` | `--top-k` | 15 | comments per post |
| | `--force` | off | overwrite existing sheets (otherwise they are kept, so no coding is lost) |
| `03_build_artist_list.py` | `--min-count` | 3 | how often an artist must appear in Track/Mix titles |
| `04_serve_annotator.py` | `annotator` | – | required: `1`, `2`, `3`, `annotator-2`, `annotator_3` … |
| | `--port` | first free port from 8765 | port of the local server |
| | `--no-browser` | off | don't open the browser |

```bash
python src/02_annotation/04_serve_annotator.py 2 --no-browser
```

The coding scheme and how to use the tool are in
[annotations/annotation_guide.md](annotations/annotation_guide.md); how Claude was prompted is in
[annotations/claude/README.md](annotations/claude/README.md).

Steps 1–2 need the raw posts from the scraper, which are not committed. Everything after step 2
runs on the committed files.

### 3. Google Trends (`src/03_google_trends`)

The exports were downloaded by hand from Google Trends into `data/raw/google_trends/<country>/`.

```bash
python src/03_google_trends/clean_trends.py
```

writes `trends_weekly.csv`, `trends_regions.csv` and `trends_queries.csv` (queries sorted into
themes) to `data/processed/`.

### 4. Analysis

The notebooks read only `data/processed/` (and `hpc/` for the Discogs checks) and save their
figures in a `figures/` folder next to them (`06_national_scenes` saves its two PNGs directly in
`notebooks/discogs/`):

- `notebooks/discogs/04_release_years` – styles and countries over time
- `notebooks/discogs/05_retagging_labels` – how much releases were re-tagged across the 19 dumps
  (2008–2026): which styles were added or removed, and whether those are new Discogs styles or old
  ones applied again, also by country. Needs `techno_clean_all.parquet` (see above)
- `notebooks/discogs/06_national_scenes` – how the nine countries' style mixes differ (heatmap)
  and whether they become more alike over time (distance from the common mix per five-year period)
- `notebooks/reddit/01_explore_reddit`, `02_reddit_vs_discogs`
- `notebooks/google_trends/01_explore_trends`, `02_trends_vs_discogs`
- `notebooks/combined/three_sources` – the three sources per subgenre
- `notebooks/combined/deeper_links` – more direct links between the sources (exploratory)

## Licence

[MIT](LICENSE)
