## Lecture 16: the cell cycle and cancer, blocking CDK4/6 {#l16}

:::story
A short lecture that turns L15 into a drug. In L15, cyclin D-Cdk phosphorylated Rb to free E2F. In L11, losing Rb was one way to cut a brake. Here: what keeps CDK4/6 in check, how tumors break that control, and why a drug that blocks only CDK4 and CDK6 (palbociclib) worked when the first, broad CDK drugs failed.
:::

### The big picture in one paragraph

CDK4 and CDK6 are the G1 Cdks. With cyclin D they phosphorylate Rb, Rb lets go of E2F, and E2F turns on the genes for S phase. Two families of inhibitor proteins keep them in check: INK4 proteins block CDK4/6 directly, and CIP/KIP proteins can either help or block. Many tumors push this module toward "go": extra cyclin D, extra CDK4, lost INK4, lost Rb, or a virus (HPV). The first CDK drugs blocked almost every Cdk, including ones the cell needs to make any mRNA, so they were toxic and weak. Palbociclib blocks only CDK4 and CDK6. It stops tumor cells in G1, but only if they still have a working Rb.

:::hook
Cyclin D + CDK4/6 → Rb phosphorylated → E2F free → S phase. Palbociclib puts the cuff back on, but only if there's still an Rb to hold E2F.
:::

### Who controls CDK4/6: INK4 and CIP/KIP

:::key
- CDK4 and CDK6 pair with D-type cyclins to drive G1 and help hyperphosphorylate Rb
- INK4 proteins (p16, p15, p18, p19) bind CDK4/6 and block cyclin D; they are switched on fast by growth-inhibitory signals
- CIP/KIP proteins (p21, p27, p57) can act as positive or negative subunits of CDK4/6 depending on conditions
- CAK adds the activating phosphate, then the complex enters the nucleus to phosphorylate Rb
*Skim:* the superscript names (INK4A, INK4B and so on) beyond knowing p16 is the famous one
:::

The short version: INK4 proteins stop cyclin D from ever using CDK4/6; CIP/KIP proteins are the two-faced ones.

The words you need:

- **CDK4 and CDK6** are the G1 Cdks. They only work with a **D-type cyclin**. Think of them as the engines that run in G1.
- **Hyperphosphorylation** means adding many phosphates. Rb with lots of phosphates can't hold E2F.
- **INK4** stands for "inhibitor of CDK4". The family is p16, p15, p18 and p19. The number is just the protein's size in kilodaltons.
- **CIP/KIP** is the other inhibitor family: p21, p27 and p57. You met p27 and p21 in L15 as the mammalian versions of yeast Sic1.

Step by step, following her figure:

1. INK4 proteins bind CDK4/6 on its own, so cyclin D can't join. Growth-inhibitory signals switch INK4 genes on quickly.
2. Cyclin D binds CDK4/6. CIP/KIP proteins can sit on this pair and either help it (by helping it assemble) or block it, depending on growth conditions.
3. CAK adds the activating phosphate (L14).
4. The active complex moves into the nucleus.
5. It phosphorylates Rb, Rb lets go of E2F, and E2F turns on transcription.

:::trap
INK4 and CIP/KIP are not the same. INK4 only blocks (and only CDK4/6). CIP/KIP can be positive or negative for CDK4/6. If a question says "always inhibits", that's INK4.
:::

:::nancy
Her slide says "CDK4/6 associate with D-type cycles". Plain version: D-type cyclins. It's a typo.
:::

{{slide:L16-1|INK4 blocks CDK4/6 alone; CIP/KIP can go either way on the cyclin D-CDK4/6 pair.}}

### The G1-S module and how cancer breaks it

:::key
- Mitogenic signals turn on the cyclin D gene (CCND1) and help cyclin D-CDK4/6 assemble
- Antiproliferative signals act through INK4 proteins
- Cancer deregulation: RB loss, CCND1 amplification, CDK4 amplification, HPV infection, loss of INK4
- Across many tumor types, CDK4/6 and CCND1 are mostly amplified, while RB is mostly deleted or mutated
:::

The short version: every way a tumor breaks this module ends the same way, with E2F free when it shouldn't be.

**CCND1** is the gene that codes cyclin D1. **Amplification** means the tumor has many extra copies of a normal gene, so it makes too much normal protein (L10).

Her five ways a tumor deregulates the module, sorted by what kind of mistake each is:

| What goes wrong | Gas pedal or brake? | Why E2F ends up free |
|---|---|---|
| CCND1 amplified | Gas pedal (oncogene) | Too much cyclin D keeps CDK4/6 busy |
| CDK4 amplified | Gas pedal (oncogene) | Too much CDK4 for the inhibitors to block |
| INK4 (p16) lost | Brake cut (tumor suppressor) | Nothing stops cyclin D binding CDK4/6 |
| RB lost | Brake cut (tumor suppressor) | Nothing holds E2F at all |
| HPV infection | Viral protein removes the brake | HPV's E7 protein binds Rb and frees E2F |

:::hook
Two pedals (cyclin D, CDK4), two brakes (INK4, Rb), one virus (HPV).
:::

:::trap
Amplified genes are gas pedals and lost genes are brakes. If a question asks which change is a tumor suppressor loss, the answer is RB or INK4, never CCND1 or CDK4.
:::

{{slide:L16-2|Mitogens and antiproliferative signals meet at cyclin D-CDK4/6, and five ways cancer breaks it.}}

{{slide:L16-3|How often CDK4/6, cyclin D1 and RB are changed across cancer types: red bars are amplification, dark blue are deletion.}}

{{fig:cdk46_cancer_hits}}

### The first CDK drugs: flavopiridol and why it failed

:::key
- First-generation pan-CDK inhibitors like flavopiridol were not specific and blocked many CDKs
- They also blocked CDK7, 8 and 9, which work in basal transcription, not the cell cycle
- They arrested cells in G1 and G2 but were also toxic to cells (cytotoxic)
- Low activity in solid tumors, some success in leukemias and lymphomas, no phase III, dropped in 2012
:::

The short version: a drug that blocks every Cdk also blocks the ones every cell needs to make mRNA, so it poisons healthy cells and does little to tumors.

The words you need:

- **Pan-CDK inhibitor** means a drug that blocks Cdks across the board ("pan" = all).
- **Basal transcription** is the everyday mRNA making every cell needs to stay alive. CDK7, CDK8 and CDK9 help RNA polymerase II do it. They have nothing to do with the cell cycle.
- **Cytotoxic** means it kills cells, healthy ones included.
- **Phase II and III trials** are the later stages of testing a drug in patients. Phase III is the big one needed before approval.

Flavopiridol blocks CDK1, 2, 4, 6 and 9 all at about the same low dose. So it stops the cycle in both G1 and G2, but also shuts down transcription, which is why it was toxic.

:::trap
Why did the pan-CDK drugs fail? Not because blocking the cell cycle doesn't work. Because they also blocked transcription Cdks (7, 8, 9), which made them toxic, and they showed little activity in solid tumors.
:::

{{slide:L16-4|Flavopiridol blocks many CDKs at similar doses.}}

### Why target only CDK4 and CDK6

:::key
- A CDK4/6 inhibitor should give one clean effect in tumors: arrest in G0/G1
- It lets Rb keep suppressing gene expression and proliferation
- It should work best in tumors where CDK4 or CDK6 is deregulated
:::

The short version: block only the G1 engine and the only thing that happens is the cell stops before S phase, with Rb still holding E2F.

Her three reasons, in plain words:

1. One clean result. Blocking only CDK4/6 should just park tumor cells in G0/G1, instead of the messy mix of arrests and cell death the pan-CDK drugs caused.
2. Rb stays in charge. If CDK4/6 can't phosphorylate Rb, Rb keeps E2F switched off.
3. The right patients. Tumors that are driven by too much CDK4/6 activity (amplified CDK4 or CCND1, lost INK4) are the ones most likely to respond.

{{slide:L16-5|Rationale for targeted inhibition of CDK4 and CDK6.}}

### Palbociclib: a selective CDK4/6 inhibitor

:::key
- Palbociclib (PD-0332991, Pfizer) selectively inhibits CDK4 and CDK6
- It caused strong G1 arrest in cell culture and in xenograft models
- Its effect depended on a functional RB protein
- It arrests the cycle by blocking phosphorylation of RB and the related proteins p107 and p130
- The first CDK4/6 inhibitor approved for breast cancer treatment
:::

The short version: palbociclib only blocks CDK4/6, so Rb stays unphosphorylated, E2F stays off, and tumor cells stop in G1. No Rb means no effect.

The words you need:

- **Selective** means it hits its target at a far lower dose than anything else. Palbociclib blocks CDK4 and CDK6 at about 10 to 15 nM, but needs more than 10 µM (about 1000 times more) to touch CDK1, 2 or 5.
- A **xenograft** is a human tumor grown in a mouse, so a drug can be tested on a living animal.
- **p107 and p130** are Rb's relatives (the "pocket proteins"). They also hold E2F family members and are also phosphorylated by CDK4/6.

:::trap
Why does palbociclib need a working Rb? Its whole job is to stop Rb being phosphorylated. If the tumor has already lost Rb, E2F is free no matter what CDK4/6 is doing, so the drug has nothing to act on. An RB-null tumor won't respond.
:::

:::exam
Likely written question in her style: "A breast tumor has an RB deletion. Would palbociclib work? Explain." Model answer: No. Palbociclib blocks CDK4/6 so Rb stays unphosphorylated and keeps E2F inactive. Without Rb, E2F is already free, so blocking CDK4/6 can't stop S phase. Its effect depends on a functional Rb.
:::

{{slide:L16-6|Palbociclib is selective for CDK4 and CDK6 and needs functional RB.}}

{{fig:cdk_drug_compare}}

### How to figure it out: will a CDK4/6 drug work? {#howto-cdk46}

1. Find where the tumor's mistake sits in the chain: INK4 → cyclin D-CDK4/6 → Rb → E2F.
2. If the mistake is upstream of Rb or at CDK4/6 (extra cyclin D, extra CDK4, lost p16), the drug can help, because Rb is still there to hold E2F once CDK4/6 is blocked.
3. If the mistake is at Rb or below (Rb lost, or HPV E7 taking Rb out), the drug can't help, because E2F is already free.
4. Say the molecular reason in one sentence: "palbociclib stops Rb phosphorylation, so it needs Rb."

### Reading her questions on this lecture {#read-l16}

| Her wording | What she's testing | How you get tricked |
|---|---|---|
| "dependent on a functional RB" | The drug works through Rb | Thinking it kills any dividing cell |
| "pan-CDK inhibitor" | Blocks transcription Cdks too | Thinking it failed because G1 arrest is useless |
| "INK4 vs CIP/KIP" | INK4 only blocks; CIP/KIP can do both | Swapping p16 and p21 |
| "deregulation in cancer" | Amplification = pedal, loss = brake | Calling CCND1 amplification a tumor suppressor loss |

### Lecture 16 on one page

| Part | Plain-English job | Remember it by |
|---|---|---|
| Cyclin D-CDK4/6 | G1 engine that phosphorylates Rb | D for Drive in G1 |
| INK4 (p16, p15, p18, p19) | Blocks CDK4/6 from binding cyclin D | INhibitor of K4 |
| CIP/KIP (p21, p27, p57) | Helps or blocks CDK4/6, depends on conditions | Two-faced |
| Cancer changes | CCND1 or CDK4 up; INK4 or RB lost; HPV | Two pedals, two brakes, one virus |
| Flavopiridol | Blocks nearly all CDKs, even transcription ones | Sledgehammer |
| Palbociclib | Blocks only CDK4/6, G1 arrest, needs Rb | Scalpel that needs Rb |
