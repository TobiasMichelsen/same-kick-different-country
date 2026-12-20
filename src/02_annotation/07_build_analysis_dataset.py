# Step 7: one annotated dataset of the 50-post sample, for analysis
#
# Every unit of the 50 sampled posts appears once, labelled by exactly one source:
#   - gold   : the 10 shared posts, gold labels (majority of 3 humans, ties resolved)
#   - human  : the 15 posts one annotator coded alone (5 per annotator)
#   - claude : the 25 `claude` posts, coded by Claude with the gold examples
# Use `source` to filter, e.g. rerun results on human-only units (gold + human)
# to check that they don't depend on Claude's labels.
#
# Artists for gold units are `artists_union` (every name any human listed), the same
# list Claude was shown in its examples. The 2-of-3 list is in gold.csv if needed.
# How each gold label was reached is in annotations/gold/gold_with_source.csv (join on unit_id).
#
# Input:  annotations/units.csv, annotations/gold/gold.csv,
#         annotations/sheets/annotator_N.csv, annotations/claude/claude.csv
# Output: data/processed/reddit_annotations.csv
#
# Run from the repo root: python src/02_annotation/07_build_analysis_dataset.py

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
ANN = ROOT / "annotations"
OUT = ROOT / "data" / "processed" / "reddit_annotations.csv"

UNIT_COLUMNS = ["unit_id", "post_id", "stratum", "unit_type", "post_title",
                "parent_text", "text", "score", "permalink"]
LABELS = ["genre_relevant", "genre_labels", "boundary", "criteria",
          "stance", "places", "artists", "notes"]
HUMANS = ["annotator_1", "annotator_2", "annotator_3"]


def read(path):
    return pd.read_csv(path, dtype=str, keep_default_na=False, encoding="utf-8-sig")


def main():
    units = read(ANN / "units.csv")

    gold = read(ANN / "gold" / "gold.csv")
    gold["artists"] = gold["artists_union"]
    gold["notes"] = ""
    parts = [gold[["unit_id"] + LABELS].assign(source="gold", annotator="gold")]

    for h in HUMANS:
        own = units.loc[units.assigned_to == h, "unit_id"]
        sheet = read(ANN / "sheets" / f"{h}.csv")
        parts.append(sheet[sheet.unit_id.isin(own)][["unit_id"] + LABELS]
                     .assign(source="human", annotator=h))

    claude = read(ANN / "claude" / "claude.csv")
    parts.append(claude[["unit_id"] + LABELS].assign(source="claude", annotator="claude"))

    labels = pd.concat(parts, ignore_index=True)
    labels[LABELS] = labels[LABELS].replace("n/a", "")
    assert not labels.unit_id.duplicated().any(), "a unit has labels from two sources"

    data = units[UNIT_COLUMNS].merge(labels, on="unit_id", how="left", validate="one_to_one")
    assert data.source.notna().all(), "some units have no labels"
    data = data[["unit_id", "post_id", "source", "annotator"] + LABELS + UNIT_COLUMNS[2:]]
    data.to_csv(OUT, index=False)

    print(f"{OUT.relative_to(ROOT)}: {len(data)} units, {data.post_id.nunique()} posts")
    print(data.groupby("source").agg(posts=("post_id", "nunique"), units=("unit_id", "size"),
                                     relevant=("genre_relevant", lambda s: (s == "1").sum())))

    uncoded = data[data.genre_relevant == ""]
    if len(uncoded):
        print(f"\nno genre_relevant yet ({len(uncoded)}):", ", ".join(uncoded.unit_id))
    gaps = data[(data.genre_relevant == "1") & ((data.boundary == "") | (data.stance == ""))]
    if len(gaps):
        print(f"\nrelevant but boundary or stance left blank ({len(gaps)}):")
        print(gaps.groupby("annotator")[["boundary", "stance"]]
              .agg(lambda s: (s == "").sum()).to_string())


if __name__ == "__main__":
    main()
