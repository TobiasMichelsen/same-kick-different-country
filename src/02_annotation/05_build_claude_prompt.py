# Step 5: build Claude's final prompt and input files
#
# Claude codes the 25 `claude` posts with the coding guide plus examples. The
# examples are the gold labels of the 10 shared posts (majority of the three
# humans, ties resolved, see annotations/gold/README.md).
#
# Input:  annotations/claude/claude_fewshot/prompt.md (the "# Examples" section is replaced),
#         annotations/gold/gold.csv, annotations/units.csv
# Output: annotations/claude/claude_fewshot/prompt.md with the examples filled in,
#         annotations/claude/claude_fewshot/input/batch_N.csv (the units to code, one file per message)
#
# Artists in the examples come from `artists_union` (every name any human listed),
# because the guide asks for every artist named and the 2-of-3 list drops real names.
#
# Run from the repo root: python src/02_annotation/05_build_claude_prompt.py

import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
FEWSHOT = ROOT / "annotations" / "claude" / "claude_fewshot"
PROMPT = FEWSHOT / "prompt.md"
GOLD = ROOT / "annotations" / "gold" / "gold.csv"
UNITS = ROOT / "annotations" / "units.csv"
INPUT_DIR = FEWSHOT / "input"

TEXT_COLUMNS = ["unit_id", "post_title", "parent_text", "text"]
LABEL_COLUMNS = ["genre_relevant", "genre_labels", "boundary", "criteria",
                 "stance", "places", "artists"]
POSTS_PER_BATCH = 5

EXAMPLES_INTRO = """\
Below are coded examples: all units of 10 posts, coded with the guide above. The labels are
the agreed version of three human annotators. Use them to see how the guide is applied in
practice, especially where the line falls between values (`genre_relevant` 0 vs 1,
`boundary` none vs include/exclude, `stance` neutral vs mixed). Do not copy labels from the
examples to the units you code: code each unit on its own text.

The examples have the input columns (`unit_id,post_title,parent_text,text`) followed by the
labels. Empty means "not applicable" (e.g. no `boundary` or `stance` when
`genre_relevant = 0`).
"""


def main():
    units = pd.read_csv(UNITS, encoding="utf-8-sig", dtype=str)
    gold = pd.read_csv(GOLD, dtype=str).set_index("unit_id")
    gold["artists"] = gold["artists_union"]

    # examples, in the order of units.csv (post first, then its comments)
    ex = units[units.unit_id.isin(gold.index)][TEXT_COLUMNS].set_index("unit_id")
    ex = ex.join(gold[LABEL_COLUMNS]).reset_index()
    assert len(ex) == len(gold), "every gold unit should have a text in units.csv"
    examples_csv = ex.to_csv(index=False).strip()

    text = PROMPT.read_text(encoding="utf-8")
    section = f"# Examples\n\n{EXAMPLES_INTRO}\n```csv\n{examples_csv}\n```\n\n# Output format"
    new, n = re.subn(r"# Examples\n.*?\n# Output format", lambda _: section, text, flags=re.S)
    assert n == 1, "prompt.md needs exactly one '# Examples' ... '# Output format' section"
    PROMPT.write_text(new, encoding="utf-8")
    print(f"prompt.md: {len(ex)} example units from {ex.unit_id.map(units.set_index('unit_id').post_id).nunique()} posts")

    # input: the `claude` posts, split into batches of whole posts
    todo = units[units.assigned_to == "claude"]
    posts = list(dict.fromkeys(todo.post_id))
    INPUT_DIR.mkdir(exist_ok=True)
    for old in INPUT_DIR.glob("batch_[0-9].csv"):
        old.unlink()
    for i in range(0, len(posts), POSTS_PER_BATCH):
        batch = todo[todo.post_id.isin(posts[i:i + POSTS_PER_BATCH])][TEXT_COLUMNS]
        path = INPUT_DIR / f"batch_{i // POSTS_PER_BATCH + 1}.csv"
        batch.to_csv(path, index=False)
        print(f"{path.relative_to(ROOT)}: {len(batch)} units")


if __name__ == "__main__":
    main()
