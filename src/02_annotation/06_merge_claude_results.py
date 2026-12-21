# Step 6: put Claude's answers into annotations/claude/claude.csv
#
# Claude answers each input batch with a CSV of unit_id + label columns. This script
# checks those answers and copies the labels into the matching rows of claude.csv
# (which keeps the post/comment text next to the labels, like the human sheets).
#
# Input:  annotations/claude/claude_fewshot/results/*.csv (every CSV in the folder,
#         so a re-run of skipped units can go in its own file)
#         annotations/claude/claude.csv (the sheet for the 25 `claude` posts)
# Output: annotations/claude/claude.csv with the label columns filled in
#
# Units Claude skipped stay empty and are listed. Invalid values stop the script.
# Rerunning is safe: labels are always taken from the result files.
#
# Run from the repo root: python src/02_annotation/06_merge_claude_results.py

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / "annotations" / "claude" / "claude_fewshot" / "results"
SHEET = ROOT / "annotations" / "claude" / "claude.csv"

LABELS = ["genre_relevant", "genre_labels", "boundary", "criteria",
          "stance", "places", "artists", "notes"]
ALLOWED = {
    "genre_relevant": {"0", "1"},
    "boundary": {"", "include", "exclude", "contested", "none"},
    "stance": {"", "positive", "negative", "mixed", "neutral"},
}
CRITERIA = {"tempo", "rhythm", "sound", "mood", "history", "place",
            "authenticity", "function", "reference", "other"}
ONLY_IF_RELEVANT = ["genre_labels", "boundary", "criteria", "stance", "places"]


def problems(r):
    out = []
    for col, ok in ALLOWED.items():
        if r[col] not in ok:
            out.append(f"{col} = {r[col]!r}")
    out += [f"criteria {c!r}" for c in r["criteria"].split(";") if c and c not in CRITERIA]
    if r["genre_relevant"] == "0":
        out += [f"{c} filled but genre_relevant = 0" for c in ONLY_IF_RELEVANT if r[c]]
    if r["genre_relevant"] == "1":
        out += [f"{c} empty but genre_relevant = 1" for c in ("boundary", "stance") if not r[c]]
    return out


def main():
    files = sorted(RESULTS.glob("*.csv"))
    answers = pd.concat([pd.read_csv(f, dtype=str, keep_default_na=False).assign(file=f.name)
                         for f in files], ignore_index=True)
    assert list(answers.columns[:-1]) == ["unit_id"] + LABELS, f"unexpected columns: {list(answers.columns)}"

    dup = answers[answers.unit_id.duplicated(keep=False)]
    assert dup.empty, f"units answered twice:\n{dup[['unit_id', 'file']]}"

    sheet = pd.read_csv(SHEET, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    unknown = set(answers.unit_id) - set(sheet.unit_id)
    assert not unknown, f"answers for units that are not in claude.csv: {sorted(unknown)}"

    bad = {r.unit_id: p for _, r in answers.iterrows() if (p := problems(r))}
    if bad:
        for uid, p in bad.items():
            print(f"invalid {uid}: {'; '.join(p)}")
        sys.exit("fix the result files and rerun")

    labels = answers.set_index("unit_id")[LABELS]
    sheet[LABELS] = ""
    hit = sheet.unit_id.isin(labels.index)
    sheet.loc[hit, LABELS] = labels.loc[sheet.loc[hit, "unit_id"]].values
    sheet.to_csv(SHEET, index=False, encoding="utf-8-sig")

    print(f"read {len(answers)} answers from {len(files)} files; claude.csv: {hit.sum()} of {len(sheet)} units coded")
    missing = sheet.loc[~hit, ["unit_id", "post_title"]]
    if len(missing):
        print("not coded yet (skipped by Claude):")
        print(missing.to_string(index=False))


if __name__ == "__main__":
    main()
