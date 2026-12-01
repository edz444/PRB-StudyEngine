# ENGL 115W final exam (Pop Culture in Poetry, Dr. Bogle, Fall 2026)

Weeks 1, 3, 4, 5 and 6 so far. Week 2 (Aaron Smith, "Brad Pitt"; Bruce Snider, "Ode to a Dolly Parton Drag Queen") and the later weeks get added as their slides arrive. Final exam date is TBA, so `EXAM = None`.

## What's published

| Thing | Where |
|---|---|
| Guide | https://claude.ai/artifact/B5zzdMjGyxWa2NUKP73RLr (`out/index.html` + `slides/`) |
| Lesson Path | https://claude.ai/artifact/52dT7bXUN9Ct5YrDcCCwKe (`out/lessons/engl115w-lesson-path.html` + `slides/`) |
| Anki deck | `out/ENGL115W_Final_Anki.apkg` |

Republish to the same URLs so Lesson Path progress (saved under the `engl115w` slug) carries over. When adding a week, add its lessons after the existing ones in that lecture's file, or as a new lecture file, and never rename or reorder existing lesson headings.

## Notes

- `PRONOUN = 'he'` swaps the engine's "her/she" labels; `LABELS` renames the guide's boxes ("Bogle's wording, decoded", "Likely on the final").
- No practice exam yet: `98_practice.md` holds predicted questions tagged `(Predicted Qn, Lx)`, built from his slide prompts. When he releases real practice questions, add them as `(Her ...)`-style tags (the regex accepts `Her` or `Predicted`).
- Poems are quoted in short phrases only. The only slide images used are his close-reading sentence (L1-21), the Paper 1 rubric (L3-9), his annotation model (L5-2) and Hughes's "I, Too" (L5-3, public domain).

## Rebuild

```bash
export COURSE=courses/engl115w-final
# slide PDFs go in source/ as L1.pdf, L3.pdf ... (gitignored)
python3 engine/tools/prep_slides.py figs 1 source/L1.pdf 21   # and 3:9, 5:2 3
make all check
```
