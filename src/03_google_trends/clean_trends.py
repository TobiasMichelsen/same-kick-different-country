"""
Clean the Google Trends exports for the topic "Techno" in Denmark, Germany and the UK.

Input : data/raw/google_trends/<folder>/time_series_<CC>.csv
                                       /by_region_<CC>.csv
                                       /top-searches_queries_<CC>.csv
                                       /rising-searches_queries_<CC>.csv
Output: data/processed/trends_weekly.csv    one row per week and country
        data/processed/trends_regions.csv   one row per region
        data/processed/trends_queries.csv   one row per related query, per list (top/rising) and country

Usage (from the repo root):
    python src/03_google_trends/clean_trends.py

The raw files are never changed. Values are Google's 0-100 index, scaled within each file
(100 = the top week, region or query in that country), so they compare shapes, not volumes.
After a re-export, rerun this script and read the warnings: the theme rules below were written
after reading the current 131 queries and may need new keywords.
"""

import re
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = ROOT / "data" / "raw" / "google_trends"
OUT_DIR = ROOT / "data" / "processed"

COUNTRIES = {"DK": "denmark", "DE": "germany", "UK": "uk"}   # code -> raw folder
LISTS = ["top", "rising"]                                    # top first: notebooks keep the first copy of a query

# ---------------------------------------------------------------- query rules

# One theme per query, first match wins. Anything not caught is "generic" (e.g. "techno music").
THEMES = [
    ("noise", r"lidl|software testing|deep learning|trump|steuerfrei|planetenparade|renault"),
    ("meme / novelty", r"viking|toddler|chicken|daddy|yoga|throat singing|da da da|ballet|ballett|odyssey"),
    ("spelling variant", r"^(tecno|tekno|techo|tekno music|tekno musik|techno t)$"),
    ("what is techno?", r"what is|meaning|genres|types of|bpm"),
    ("outfit", r"outfit"),
    ("festival / event", r"festival|fest\b|tomorrowland|creamfields|nature one|parookaville|hive|xxl|"
                         r"events?|veranstaltung|party|rave\b|raves\b|freitag|toget|ticketswap|resident advisor|heute"),
    ("artist / DJ", r"charlotte de witte|sara landry|anyma|fantasm|scooter|\bdjs?\b|artists"),
    ("place / club", r"berlin|london|copenhagen|köln|frankfurt|hamburg|münchen|stuttgart|düsseldorf|"
                     r"holland|belgien|schweiz|amsterdam|club|berghain|culture box|szene|near me|uk\b|german"),
    ("subgenre / style", r"hard|melodic|acid|minimal|industrial|dark|dub|detroit|schranz|ambient|peak time|"
                         r"jazzy|hardcore|house|90er|rock"),
    ("tools / platforms", r"ableton|soundcloud|beatport|radio|mix"),
]

# Subgenre names found in the query lists, and the Discogs styles they were matched to by hand.
# An empty list = no Discogs style (Discogs doesn't use the name, or it is a place or decade).
SUBGENRES = {
    "hard techno": ["Hard Techno"],
    "melodic techno": [],
    "acid techno": ["Acid"],
    "minimal techno": ["Minimal", "Minimal Techno"],
    "industrial techno": ["Industrial"],
    "dark techno": [],
    "dub techno": ["Dub Techno"],
    "detroit techno": [],
    "schranz": ["Schranz"],
    "ambient techno": ["Ambient"],
    "peak time": [],
    "jazzy techno": [],
    "hardcore techno": ["Hardcore"],
    "techno house": ["Tech House"],    # closest style; could also be people searching both
    "90er techno": [],
}

STYLE_SEP = " | "


def theme(query):
    for name, pattern in THEMES:
        if re.search(pattern, query):
            return name
    return "generic"


def subgenre(query):
    found = [g for g in SUBGENRES if g in query]
    if len(found) > 1:
        raise ValueError(f"query {query!r} matches several subgenres: {found}")
    return found[0] if found else None


def to_number(change):
    """Google's growth label -> percent. "1,000%" -> 1000.0, "Breakout" (> 5000%) -> inf."""
    s = str(change).replace(",", "").replace("%", "").strip()
    if s == "Breakout":
        return np.inf
    return float(s)


# ---------------------------------------------------------------- loading

def load_weekly():
    frames = []
    for code, folder in COUNTRIES.items():
        t = pd.read_csv(RAW_DIR / folder / f"time_series_{code}.csv", parse_dates=["Time"])
        t.columns = ["week", "interest"]
        t["country"] = code
        frames.append(t)
    return pd.concat(frames, ignore_index=True)[["week", "country", "interest"]]


def load_regions():
    frames = []
    for code, folder in COUNTRIES.items():
        r = pd.read_csv(RAW_DIR / folder / f"by_region_{code}.csv")
        r.columns = ["region", "interest"]
        r["country"] = code
        frames.append(r)
    return pd.concat(frames, ignore_index=True)[["country", "region", "interest"]]


def load_queries():
    frames = []
    for code, folder in COUNTRIES.items():
        for kind in LISTS:
            q = pd.read_csv(RAW_DIR / folder / f"{kind}-searches_queries_{code}.csv")
            q.columns = ["query", "interest", "change"]
            q["country"] = code
            q["list"] = kind
            q["rank"] = range(1, len(q) + 1)     # position in Google's list
            frames.append(q)
    q = pd.concat(frames, ignore_index=True)

    q["query"] = q["query"].str.strip().str.lower()
    q["change_pct"] = q["change"].map(to_number)
    q["breakout"] = q["change"].eq("Breakout")
    q["theme"] = q["query"].map(theme)
    q["noise"] = q["theme"].eq("noise")
    q["subgenre"] = q["query"].map(subgenre)
    q["discogs_style"] = q["subgenre"].map(lambda g: STYLE_SEP.join(SUBGENRES[g]) if pd.notna(g) else "")
    return q[["country", "list", "rank", "query", "interest", "change", "change_pct", "breakout",
              "theme", "noise", "subgenre", "discogs_style"]]


# ---------------------------------------------------------------- checks

def check(weekly, regions, queries):
    """Stop on broken data, warn on known problems."""
    problems = []

    for name, df in [("weekly", weekly), ("regions", regions), ("queries", queries)]:
        if df["interest"].isna().any():
            problems.append(f"{name}: missing interest values")
        if not df["interest"].between(0, 100).all():
            problems.append(f"{name}: interest outside 0-100")

    for name, df in [("weekly", weekly), ("regions", regions)]:
        peaks = df.groupby("country")["interest"].max()
        if not (peaks == 100).all():
            problems.append(f"{name}: a country has no 100 (not scaled within itself?): {peaks.to_dict()}")

    weeks = weekly.groupby("country")["week"].apply(lambda s: tuple(s.sort_values()))
    if weeks.nunique() != 1:
        problems.append("weekly: countries cover different weeks")
    gaps = weekly.groupby("country")["week"].apply(lambda s: s.sort_values().diff().dropna().dt.days.unique().tolist())
    if any(g != [7] for g in gaps):
        problems.append(f"weekly: weeks are not 7 days apart: {gaps.to_dict()}")
    if weekly["week"].dt.day_of_week.ne(6).any():
        problems.append("weekly: weeks don't start on Sunday")

    if queries["change_pct"].isna().any():
        problems.append("queries: growth labels that could not be read")
    if queries.duplicated(["country", "list", "query"]).any():
        problems.append("queries: same query twice in one list")

    if problems:
        raise SystemExit("Data problems:\n  " + "\n  ".join(problems))

    # known issue in the current exports: both DK files are the same list, sorted differently
    for code in COUNTRIES:
        q = queries[queries["country"] == code]
        top = set(q.loc[q["list"] == "top", "query"])
        rising = set(q.loc[q["list"] == "rising", "query"])
        if top == rising:
            print(f"WARNING {code}: top and rising lists hold the same {len(top)} queries "
                  f"(exported the same list twice?). Re-export with the other list selected.")

    generic = sorted(set(queries.loc[queries["theme"] == "generic", "query"]))
    print(f"note: {len(generic)} queries have no theme ('generic'); check after a re-export:")
    print("   ", ", ".join(generic))


# ---------------------------------------------------------------- main

def main():
    weekly = load_weekly()
    regions = load_regions()
    queries = load_queries()
    check(weekly, regions, queries)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    weekly.to_csv(OUT_DIR / "trends_weekly.csv", index=False)
    regions.to_csv(OUT_DIR / "trends_regions.csv", index=False)
    queries.to_csv(OUT_DIR / "trends_queries.csv", index=False)

    print()
    print(f"trends_weekly.csv   {len(weekly):>4} rows  ({weekly['week'].nunique()} weeks, "
          f"{weekly['week'].min():%Y-%m-%d} to {weekly['week'].max():%Y-%m-%d})")
    print(f"trends_regions.csv  {len(regions):>4} rows  {regions.groupby('country').size().to_dict()}")
    print(f"trends_queries.csv  {len(queries):>4} rows  ({queries['query'].nunique()} distinct queries, "
          f"{int(queries['noise'].sum())} noise rows, "
          f"{queries['subgenre'].nunique()} subgenres)")


if __name__ == "__main__":
    main()
