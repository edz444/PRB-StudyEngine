# NotebookLM video prompt (one prompt for every lecture)

Make one notebook per lecture. Add that lecture's slide PDF (and transcript if there is one) as the source, then paste this into Video Overview, customize. The per-lecture prompts for MBB 322 midterm 2 are in the course's notebooklm setup file.

```
Teach this lecture to a university cell biology student studying for a cumulative final. Assume he has not seen the material before.

How to teach:
- Plain English first, then the technical term. Define every term the first time it appears, in one short sentence.
- Use an everyday analogy for each big idea (switches, locks and keys, gas pedals and brakes, a demolition crew).
- Go through pathways one step at a time, in order. Give every protein its job title as you go, like "Sos is the GEF that switches Ras on" or "Cdc25 is the phosphatase that removes the brake."
- Follow the order of the slides. Show the slide figure while explaining it and point out what each label means.
- After each section, give one short memory trick and one exam trap: a common mix-up, a swap between similar names, or a direction that is easy to flip.
- Where the professor's wording is confusing or a typo, quote it and then say what it actually means.

What to emphasize:
- Compare and contrast. Whenever two things are easy to confuse, say how they differ side by side (for example kinase vs phosphatase, inhibitory vs activating phosphate, intrinsic vs extrinsic pathway).
- "What happens if" reasoning. For key proteins, explain what happens if the protein is missing, blocked, stuck on, or can't be destroyed, and whether the signal never starts or never stops.
- Connect each idea back to earlier lectures when it reuses them (G proteins, GEFs and GAPs, phosphorylation, ubiquitin destruction, Ras, Rb, p53).

Written-answer practice:
- End with two or three short-answer questions in the professor's style ("predict and justify," "true or false and explain," "contrast X and Y").
- Model each answer in three parts: the outcome, the specific molecule and how it works, then the link between them.

Tone: clear, friendly and concise, like a good TA. No filler, no hype, and don't skip steps.
```

If NotebookLM trims it, cut the "Written-answer practice" section first.
