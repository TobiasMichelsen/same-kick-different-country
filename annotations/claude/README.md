# Claude annotations

Everything the model annotates, plus exactly what it was asked, so the run can be
reported and repeated.

| File | Contents |
|---|---|
| `claude_zeroshot/prompt_zeroshot.md` | The exact zero-shot prompt: instructions, coding guide version, model id and date (no examples) |
| `claude_zeroshot/claude_zeroshot.csv` | Blank input sheet of the 10 shared posts |
| `claude_zeroshot/claude_zeroshot_coded.csv` | The 10 shared posts coded with the zero-shot prompt (annotator 4 in the agreement notebook) |
| `claude_fewshot/prompt.md` | The exact final prompt: instructions, coding guide version, the gold-coded examples, model id and date |
| `claude.csv` | The 25 posts assigned to `claude` in `../sample_posts.csv`, coded with `claude_fewshot/prompt.md`; filled in by `src/02_annotation/06_merge_claude_results.py` |
| `claude_fewshot/input/batch_N.csv` | The units of those 25 posts, 5 posts per file, as pasted into the session |
| `claude_fewshot/results/batch_N.csv` | Claude's answer to each batch, unchanged |

The sheets use the same columns as `../sheets/annotator_N.csv`, so the agreement
script can read human and model sheets the same way. Units Claude was unsure about
are explained in the `notes` column.

## Procedure (decided 2026-11-17)


1. **Human sheets and zero-shot run.** The three annotators code their 25 posts each:
   the 10 shared posts and 5 posts each codes alone. Meanwhile Claude codes the 10
   shared posts with the coding guide only, no examples (`claude_zeroshot.csv`). This
   run uses no human labels, so it can happen before the sheets are finished.
2. **Few-shot prompt.** The prompt is the coding guide plus examples taken **only**
   from the posts coded by a single annotator (5 from each annotator, 15 in total).
   Human labels for the 10 shared posts never go into the prompt.
3. **Agreement check.** In a fresh session, Claude codes the 10 shared posts with the
   few-shot prompt. 
4. **Decision.** If the few-shot agreement holds up, Claude codes the 25 `claude`
   posts and the extra posts with the same prompt. If not, the guide is tightened and
   step 3 is repeated.

**Change (2026-12-20).** Steps 2–4 were replaced: no separate few-shot agreement check
was run. Claude's reliability is measured by the zero-shot run against the gold
(`notebooks/annotation/agreement.ipynb`). The final prompt uses the **gold labels of the 10
shared posts** as examples (built by `src/02_annotation/05_build_claude_prompt.py`), and
Claude codes the 25 `claude` posts with it. Because the examples are the evaluation posts,
the gold can no longer test this final prompt; report the zero-shot agreement as the
reliability estimate.

To run: open a fresh session, paste `claude_fewshot/prompt.md` from "PROMPT START" down,
then send `claude_fewshot/input/batch_1.csv` … `batch_5.csv` one message at a time. Save
each answer unchanged in `claude_fewshot/results/`, run
`python src/02_annotation/06_merge_claude_results.py` to fill in `claude.csv`, and fill in
the date in the header of `prompt.md`. Units Claude skips are listed by the merge script;
send them again (e.g. `input/batch_1_skipped.csv`) and save the answer as another file in
`results/`.

