# ENGL 115W final exam (Pop Culture in Poetry, Dr. Bogle, Fall 2026)

Weeks 1 and 3 to 12. Week 12 (`l12`, `guide/00b_exam.md`) is first in `LECS` because it holds the exam format and his model short answers; every other unit is practice for it. Week 2 (Aaron Smith, "Brad Pitt"; Bruce Snider, "Ode to a Dolly Parton Drag Queen") gets added when its slides arrive. Final exam date is TBA, so `EXAM = None`.

Exam (from W12): 120 min, closed book, all poems supplied. A: 20 MC (20 min). B: short answer on three extracts, (a) 4 marks + (b) 6 marks each (35 min). C: one comparative essay on any two of four poems, 500 to 700 words (60 min). The essay poems are "new" and go up on Canvas before the exam: add them as a new unit when they appear.

## What's published

| Thing | Where |
|---|---|
| Guide | https://claude.ai/artifact/B5zzdMjGyxWa2NUKP73RLr (`out/index.html` + `slides/`) |
| Lesson Path | https://claude.ai/artifact/52dT7bXUN9Ct5YrDcCCwKe (`out/lessons/engl115w-lesson-path.html` + `slides/`) |
| Anki deck | `out/ENGL115W_Final_Anki.apkg` |

Republish to the same URLs so Lesson Path progress (saved under the `engl115w` slug) carries over. When adding a week, add its lessons after the existing ones in that lecture's file, or as a new lecture file, and never rename or reorder existing lesson headings.

## Notes

- `PRONOUN = 'he'` swaps the engine's "her/she" labels; `LABELS` renames the guide's boxes ("Bogle's wording, decoded", "Likely on the final").
- `98_practice.md`: his own W12 questions are tagged `(His Qn, L12)` and come first in the boss level; predicted ones in his (a)/(b) format are `(Predicted Qn, Lx)`. The tag regex accepts Her, His, Their or Predicted.
- Poems are quoted in short phrases only. Slide images used: his close-reading sentence (L1-21), the Paper 1 rubric (L3-9), his annotation model (L5-2), Hughes's "I, Too" (L5-3, public domain) and the exam format (L12-12). Week 9's slides hold only key terms, so that unit teaches the terms and tells him to reread his printed copies.

## Rebuild

```bash
export COURSE=courses/engl115w-final
# slide PDFs go in source/ as L1.pdf, L3.pdf ... (gitignored)
python3 engine/tools/prep_slides.py figs 1 source/L1.pdf 21   # and 3:9, 5:2 3
make all check
```
