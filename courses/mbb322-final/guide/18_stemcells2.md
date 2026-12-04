## Lecture 18: stem cells II, ES cells, iPS cells and organoids {#l18}

:::story
Chapter 22 continued. L17 was about stem cells already in the body. This one is about the most powerful stem cells (embryonic stem cells), how the embryo resets a cell to that state, and the trick that reverses the arrow: taking an adult cell and reprogramming it back to a stem cell (iPS cells). It ends with what these cells are for, growing organoids and treating disease.
:::

### The big picture in one paragraph

Early in the embryo, the inner cell mass is a ball of pluripotent cells, and the genome is reset by stripping off DNA methylation so any gene can be switched on. Those cells, grown in a dish, are embryonic stem (ES) cells: pluripotent, able to make any body cell, kept that way by three transcription factors (Oct4, Sox2, Nanog) and high telomerase. Yamanaka showed that forcing just four factors (OSKM) into an adult cell reprograms it back to a pluripotent iPS cell, no embryo needed. Reprogramming is slow and rare because it means rewriting the chromatin. ES and iPS cells can be pushed to make specific cell types, grow 3D organoids, and may treat disease by making patient-matched cells (like insulin-making beta cells).

:::hook
Embryo resets the cell to pluripotent. Yamanaka's four factors rewind an adult cell to the same state.
:::

### The early embryo and resetting the genome

:::key
- Three days after fertilization the 8-cell embryo becomes the 16-cell embryo and compacts, held together by E-cadherin
- The blastocyst (about 64 cells) has two parts: trophectoderm (makes extraembryonic tissue) and inner cell mass (makes the embryo proper)
- The embryo's DNA is demethylated, erasing 5-methylcytosine marks from sperm and egg
- Erasing that epigenetic memory resets the chromatin and restores totipotency and pluripotency
:::

The short version: the early embryo wipes the chemical tags off the DNA, so the new genome starts with a clean slate and can become any cell.

The words you need: **compaction** is when the loose ball of cells squeezes together, using E-cadherin (L3). The **blastocyst** is the hollow ball stage; its outer **trophectoderm** becomes placenta and its inner **inner cell mass** becomes the body. **DNA methylation** is a chemical tag (a methyl group on cytosine, 5-methylcytosine) that silences genes; **demethylation** removes it. **Epigenetic** means a change in gene activity that doesn't change the DNA sequence itself.

:::trap
The inner cell mass is pluripotent, not totipotent. It makes the whole body but not the placenta (that's the trophectoderm). Only the fertilized egg and its first few divisions are totipotent (L17).
:::

{{slide:L18-1|The early mouse embryo: 8-cell to blastocyst, with inner cell mass and trophectoderm.}}

{{fig:blastocyst}}

### Making embryonic stem (ES) cells

:::key
- The inner cell mass is separated from the trophoblast and plated in a dish with a growth-supporting medium
- The colonies can be dissociated, replated, and grown as ES cell lines for many generations, or frozen
- ES cells can be pushed to differentiate into many cell types, or form multicellular aggregates (embryoid bodies) that differentiate into many tissues
- Put back into a blastocyst, ES cells join the embryo and make all tissues, so they are pluripotent (but not extraembryonic)
- They have high telomerase, which adds TTAGGG to chromosome ends, so they divide indefinitely without losing telomeres
:::

The short version: scoop out the inner cell mass, grow it in a dish, and you have a line of pluripotent cells that can become almost anything and never run down their telomeres.

The words you need: an **ES cell line** is a population of ES cells that keeps growing in culture. An **embryoid body** is a ball of ES cells that starts differentiating into several tissues. **Telomerase** (L9) adds the repeat TTAGGG to the ends of chromosomes (telomeres), so the cell doesn't hit the end-shortening limit that stops normal cells.

:::trap
Pluripotent, not totipotent: ES cells make every body cell but not the placenta. The proof is the blastocyst injection, where they join every tissue of the embryo.
:::

:::hook
ES cells = inner cell mass in a dish, kept young by telomerase.
:::

{{slide:L18-2|Growing an ES cell line from the inner cell mass.}}

{{slide:L18-3|ES cells differentiate into many cell types.}}

{{slide:L18-4|ES cells put back into a blastocyst join all tissues.}}

### Keeping ES cells pluripotent: Oct4, Sox2, Nanog

:::key
- Oct4, Sox2 and Nanog are three transcription factors required to specify the inner cell mass and ES cells
- Losing Oct4 or Sox2 makes the inner cell mass differentiate into trophectoderm
- They bind the control regions of many genes for proliferation and self-renewal
- Added signals keep ES cells pluripotent: LIF (activates STAT3), Wnt (activates β-catenin), BMP4 (activates Smads); these act at sites occupied by Oct4, Sox2 and Nanog
- Chromatin regulators silence genes that would trigger differentiation
:::

The short version: three master transcription factors hold the pluripotent state, helped by signals (LIF, Wnt, BMP4) and by chromatin regulators that keep the differentiation genes shut.

The three signals pull in pathways you know: **LIF** works through JAK-STAT (L10), **Wnt** through β-catenin (L11), **BMP4** through Smads (L11). They all end up at the genes Oct4, Sox2 and Nanog sit on.

:::trap
Oct4, Sox2 and Nanog don't just mark ES cells, they maintain them. Knock out Oct4 or Sox2 and the cells differentiate into trophectoderm. The signals (LIF, Wnt, BMP4) support these factors, they don't replace them.
:::

:::hook
OSN keeps them young: Oct4, Sox2, Nanog. LIF, Wnt, BMP4 hold the door.
:::

{{slide:L18-5|Oct4, Sox2 and Nanog control ES cell pluripotency.}}

{{fig:es_factors}}

### Induced pluripotent stem (iPS) cells: the Yamanaka factors

:::key
- iPS cells are adult cells genetically reprogrammed back to an embryonic-stem-cell-like state by forcing in key factors
- Yamanaka tested 24 genes in mouse fibroblasts and found a core set: Oct4, Sox2, Klf4 and Myc (OSKM, the Yamanaka factors)
- iPS cells propagate indefinitely and can make a chimeric animal when put into a blastocyst, giving rise to any cell type
- Yamanaka won the 2012 Nobel Prize for showing mature cells can be reprogrammed to pluripotency
:::

The short version: force four genes into an adult skin cell and it rewinds into a pluripotent stem cell, no embryo needed.

The words you need: a **fibroblast** is a common connective-tissue cell, easy to grow, used as the starting adult cell. **Transfection** is putting genes into cells in culture. **OSKM** is Oct4, Sox2, Klf4, Myc. A **chimeric animal** is a mouse built from two cell populations; if iPS cells make a chimera, they joined every tissue, proving pluripotency.

:::trap
OSKM is not the same list as the ES maintenance trio. Two overlap (Oct4, Sox2), but reprogramming swaps Nanog for Klf4 and adds Myc. Don't write Nanog as a Yamanaka factor.
:::

:::exam
Her-style written question: "Why was it surprising that four transcription factors could make an iPS cell?" Model answer: An adult cell's identity was thought to be locked in by stable chromatin marks. Yamanaka showed that forcing in Oct4, Sox2, Klf4 and Myc could rewrite that program and return the cell to a pluripotent state, reversing differentiation.
:::

{{slide:L18-6|Yamanaka's screen found OSKM: Oct4, Sox2, Klf4, Myc.}}

{{fig:ips_making}}

### Selecting iPS cells, and why reprogramming is hard

:::key
- Reprogramming is rare, so a selection trick is used: the Fbx15 (or Nanog) promoter drives a resistance gene and is only active in ES-like cells
- Only the few cells that truly reprogram survive the drug
- Reprogramming is also slow: more than 10 days for fibroblasts to show iPS markers
- It needs big changes in gene expression and chromatin structure
:::

The short version: only a handful of treated cells actually reprogram, so you tie survival to a gene that only switches on in the reprogrammed state and let the drug kill the rest.

The words you need: a **promoter** is the on-switch region of a gene. The **Fbx15 promoter** is only active in ES-like cells, so hooking it to a drug-resistance gene means only reprogrammed cells survive the drug. Reprogramming is hard because it means reversing stable chromatin marks, which takes time and rarely finishes.

:::trap
The low efficiency and slowness are the point: locking in a cell's identity is what the chromatin does, so reversing it is rare. The selection step doesn't make reprogramming happen, it just finds the rare cells that did it.
:::

{{slide:L18-7|The Fbx15 promoter is only active in ES-like cells, so it selects iPS cells.}}

{{slide:L18-8|Reprogramming is a slow, stepwise upheaval of gene control.}}

### Boosting reprogramming: rewriting chromatin

:::key
- Somatic (adult) genes sit in active chromatin; pluripotency genes are buried in repressive heterochromatin
- Reversing these marks dramatically boosts reprogramming efficiency
- Helpers include chromatin remodelers, histone acetyltransferases and deacetylases, histone methyltransferases and demethylases, histone variants, DNA demethylases, and specific lncRNAs and miRNAs
:::

The short version: the adult program is written in the chromatin, so anything that helps erase the old marks and open the pluripotency genes makes reprogramming work better.

The words you need: **heterochromatin** is tightly packed, silenced DNA; **active chromatin** is open and readable. To reprogram, the cell must close the adult genes and open the pluripotency genes, which is why chromatin-modifying enzymes help so much.

:::hook
Reprogramming is editing the filing system, not just the files. Open the pluripotency drawer, lock the adult one.
:::

{{slide:L18-9|Chromatin and DNA modifiers that boost reprogramming efficiency.}}

### What ES and iPS cells are for: differentiation and organoids

:::key
- ES or iPS cells can be pushed to make specific cell types by adding the right factors
- They can also grow into 3D organoids, small organ-like structures
- CNS organoids can recreate different brain-region identities
:::

The short version: give the cells the right signals and they make the cell type or mini-organ you want.

An **organoid** (L17) is a 3D mini-organ grown from stem cells. Different factor combinations make different organoids, and brain (CNS) organoids can even take on different regional identities, giving a model to study development and disease in a dish.

{{slide:L18-10|Differentiating iPS cells into many cell types in culture.}}

{{slide:L18-11|ES or iPS cells grow 3D organoids.}}

### iPS cells in medicine

:::key
- iPS cells promise patient-matched cells for drug discovery and disease treatment
- A patient's own cells can be reprogrammed, corrected, differentiated, and used to study or treat their disease
- Insulin-secreting beta islet cells made from iPS or ES cells lowered blood glucose in diabetic mice
:::

The short version: make stem cells from a patient's own skin, fix the mutation, turn them into the needed cell type, and give them back, avoiding immune rejection.

Because iPS cells come from the patient, cells made from them match the patient's immune system. The beta cell example: iPS or ES cells were turned into insulin-making pancreatic cells and transplanted into diabetic mice with an insulin-gene mutation, and the mice's high blood glucose came down.

:::hook
Patient's own skin to patient's own cure: reprogram, repair, redifferentiate, return.
:::

{{slide:L18-13|The promise of iPS cells: patient-specific cells for disease study and treatment.}}

{{slide:L18-14|iPS- or ES-derived beta cells lower blood glucose in diabetic mice.}}

### How to figure it out: ES vs iPS, and what proves pluripotency {#howto-ips}

1. Source: ES cells come from the inner cell mass of an embryo; iPS cells come from an adult cell reprogrammed with OSKM. End state is similar; the starting point differs.
2. Maintenance vs reprogramming: Oct4, Sox2, Nanog maintain ES cells; Oct4, Sox2, Klf4, Myc reprogram an adult cell.
3. Proof of pluripotency: the cells join all tissues of a chimeric animal (or form every cell type), but not the placenta.
4. Why reprogramming is hard: it reverses stable chromatin marks, so it is slow and rare.

### Reading her questions on this lecture {#read-l18}

| Her wording | What she's testing | How you get tricked |
|---|---|---|
| "inner cell mass" | Pluripotent, not totipotent | Calling it totipotent |
| "Oct4, Sox2, Nanog" | Maintain ES pluripotency | Listing them as the Yamanaka factors |
| "OSKM / Yamanaka factors" | Oct4, Sox2, Klf4, Myc reprogram adult cells | Writing Nanog instead of Klf4/Myc |
| "demethylation" | Resets the genome to pluripotent | Thinking it changes the DNA sequence |
| "chimeric animal" | Proof iPS cells are pluripotent | Thinking it's how iPS cells are made |
| "telomerase" | Lets ES cells divide indefinitely | Forgetting the L9 link |

### Lecture 18 on one page

| Part | Plain-English job | Remember it by |
|---|---|---|
| Inner cell mass | Pluripotent ball in the blastocyst | Body, not placenta |
| Demethylation | Wipes DNA tags, resets genome | Clean slate |
| ES cells | Inner cell mass grown in a dish | Pluripotent, high telomerase |
| Oct4, Sox2, Nanog | Maintain ES pluripotency | OSN keeps them young |
| LIF, Wnt, BMP4 | Signals that keep ES cells undifferentiated | JAK-STAT, β-catenin, Smads |
| iPS cells | Adult cell reprogrammed to pluripotent | Rewind the tape |
| OSKM | Oct4, Sox2, Klf4, Myc | Yamanaka's four |
| Fbx15 selection | Survival only in reprogrammed cells | Catch the rare ones |
| Chromatin reset | Why reprogramming is slow and rare | Rewrite the filing system |
| Organoids | 3D mini-organs from stem cells | Organ in a dish |
| iPS medicine | Patient-matched cells, e.g. beta cells | Own skin to own cure |
