## Lecture 13: the cell cycle {#l13}

:::story
Chapter 13. Cancer is cells dividing when they shouldn't, so now we look at the machine that controls division itself. The control parts are kinases again (Lecture 4), switched on by partner proteins whose levels rise and fall. Rb from Lecture 11 is one of the brakes on this machine.
:::

### The big picture in one paragraph

A dividing cell goes around a loop: grow, copy the DNA, grow and check, divide. The loop is driven by enzymes called cyclin-dependent kinases (Cdks). A Cdk is an engine that is always there, but it only runs when its key, a cyclin, is present, and cyclin levels go up and down each cycle. The lecture is mostly the detective story of how yeast genetics, frog eggs and sea urchins found that machine.

:::hook
Cdk is the engine, cyclin is the key. No key, no go.
:::

### The phases of the cell cycle

:::key
- G1, S (DNA copied), G2, M (mitosis and cytokinesis); interphase = G1 + S + G2
- A fast human cell: about 24 h (M 30 to 60 min, G1 about 9 h, S about 10 h, G2 about 4.5 h)
- Different cell types differ mainly in the length of G1
- Cells that stopped dividing for good are in G0
- Fast embryos: cycles as short as 30 minutes with no G1
:::

The short version: two gaps, a copying phase and a dividing phase, with G1 as the stretchy part.

G stands for gap. In **G1** the cell grows and does its normal work. In **S** (synthesis) it copies its DNA, going from 2n to 4n in a diploid cell. In **G2** it grows more and prepares for mitosis. **M** phase is mitosis (dividing the nucleus) and cytokinesis (dividing the cytoplasm). Everything except M is called **interphase**.

A rapidly dividing human cell takes about 24 hours. Mitosis, the dramatic part, takes only 30 to 60 minutes. Most of the variation between cell types comes from **G1**. Fully differentiated cells that have stopped dividing permanently are in **G0**. A fast yeast cell cycles in about 1.5 hours, and early embryos can cycle in 30 minutes by skipping G1 and racing through S, living off the stockpile in the egg.

:::hook
Go Shopping, Go to the Mall: G1, S, G2, M.
:::

{{slide:L13-1|The phases of the eukaryotic cell cycle.}}

{{fig:cc_wheel}}

### How to tell which phase a cell is in

:::key
- BrdU or EdU (thymidine analogs) mark cells in S phase; BrdU is detected with an antibody, EdU with a click reaction
- Stains for chromosomes and the spindle, or fluorescent tagged proteins, mark other phases
- Flow cytometry measures DNA per cell: G1 = 2n, G2/M = 4n, S in between
:::

The short version: label new DNA, look at the chromosomes, or measure how much DNA each cell has.

**BrdU** and **EdU** pretend to be thymidine, so only cells copying their DNA take them in. BrdU is found with a fluorescent antibody; EdU is found with a copper "click" reaction that attaches a fluorescent azide.

**Flow cytometry** stains the DNA and measures how bright each cell is. Cells before copying (G1) have one amount, cells after copying (G2 and M) have twice as much, and S phase cells fall in between. You get two peaks with a valley of S cells.

{{slide:L13-5|Flow cytometry: two DNA peaks with S phase cells between.}}

{{fig:cc_dna_content}}

### Cell fusion: something in the cytoplasm drives the cycle

:::key
- Fuse an S phase cell with a G1 cell and the G1 nucleus starts copying its DNA
- Fuse an M phase cell with an interphase cell and the other nucleus enters mitosis
- So diffusible factors control the cycle
:::

The short version: the cytoplasm of a cell in S or M can push another nucleus forward.

These fusion experiments said the cycle is driven by something that can spread through the cytoplasm. Frog biochemistry and yeast genetics in the 1970s then found what it was: cyclin-dependent kinases, conserved from yeast to humans.

{{slide:L13-6|Cell fusion experiments.}}

### Yeast genetics: Hartwell and Nurse

:::key
- Lee Hartwell screened temperature-sensitive budding yeast mutants that stopped at specific stages: cdc (cell division cycle) mutants
- Bud size shows where each budding yeast cell is in the cycle
- cdc28 arrests before budding or DNA replication; cdc15 arrests after anaphase and can't finish cytokinesis
- Paul Nurse found wee mutants in fission yeast that divide at a smaller size because they enter mitosis too early
- Fission yeast cdc2 controls entry into mitosis (G2/M)
:::

The short version: mutants that get stuck at one step tell you which gene runs that step.

A gene the cell cycle needs can't simply be broken, or the cell dies and you can't grow it. So **Lee Hartwell** used **temperature-sensitive** mutants of budding yeast: fine at a cool temperature, broken when warm. At the warm temperature every cell piles up at the step that needs the broken protein. Because the bud grows through the cycle, the bud size tells you where the cells stopped. He found mutants in 35 genes, called **cdc** mutants. **cdc28** mutants stop before budding or DNA replication; **cdc15** mutants finish anaphase but can't exit mitosis and do cytokinesis.

**Paul Nurse**, using fission yeast, also found **wee** mutants that divide at a smaller size. They still finished the cycle, so the gene wasn't building anything; it was a timing control, letting cells into mitosis too early. ("Wee" because the first one was found in Scotland.) The key gene was **cdc2**, which controls entry into mitosis, the G2/M transition. Losing cdc2 stops cells entering mitosis, so they grow long; an overactive form makes small wee cells.

:::trap
Temperature-sensitive mutants are used because a fully broken cell cycle gene would kill the cell.
:::

{{slide:L13-11|Fission yeast: cdc and wee mutants.}}

### Frog eggs and MPF

:::key
- Frog oocytes copy their DNA and stay arrested in G2 for months; progesterone triggers maturation into meiosis, arresting again at metaphase of meiosis II until fertilized
- Cytoplasm from a mature egg makes an arrested oocyte mature: Maturation Promoting Factor (MPF)
- MPF activity also peaks before each mitosis in the early embryo and is in all mitotic cells
:::

The short version: frog eggs carry a transferable "go into division" factor.

Frog (*Xenopus*) oocytes copy their DNA and then wait in G2 for months while they grow. Progesterone releases them into meiosis, and they stop again at metaphase of meiosis II until fertilized. Injecting cytoplasm from a mature egg into an arrested oocyte makes it enter meiosis too, so the egg contains a factor, named **MPF** (maturation promoting factor). MPF activity also rises right before each mitosis in the early embryo, and is present in every mitotic cell tested.

{{slide:L13-14|MPF moves an arrested oocyte into meiosis and peaks before each mitosis.}}

### Putting it together: Cdks and cyclins

:::key
- Budding yeast CDC28 and fission yeast CDC2 are homologous protein kinases: cyclin-dependent kinases (Cdks)
- Human cdc2 works in yeast, so the control of mitosis is conserved from yeast to humans
- Purified MPF is a kinase made of a 32 kDa protein (Cdc2/Cdk1) and a 45 kDa protein (a cyclin)
- Tim Hunt found cyclin in sea urchin embryos: its levels rise and fall, peaking at mitosis
- Cdks are only active when bound to cyclin; Cdk levels stay steady, cyclin levels cycle
- Hartwell, Nurse and Hunt shared the 2001 Nobel Prize
:::

The short version: yeast found the engine, frogs found the engine plus a partner, and sea urchins showed the partner comes and goes.

When CDC28 and CDC2 were cloned, both turned out to be protein kinases similar to each other, named **cyclin-dependent kinases (Cdks)**. The human version of cdc2 is 63% identical and can replace the yeast gene, so the basic control of mitosis is the same from yeast to humans.

Meanwhile, purified frog MPF had kinase activity and two proteins, 32 and 45 kDa. Antibodies to Cdc2 recognized the 32 kDa one. The 45 kDa protein came from sea urchins: **Tim Hunt** found a protein whose levels peaked at every mitosis and then disappeared, and named it **cyclin**.

So MPF = Cdk1 (Cdc2) + cyclin B. **Cdks are only active when bound to cyclins.** The Cdk stays at a constant level; the cyclin is made and destroyed each cycle, and Cdk activity follows the cyclin.

:::hook
MPF = Cdk + cyclin. Cyclin cycles; Cdk stays.
:::

:::trap
It's the cyclin levels that oscillate, not the Cdk levels.
:::

{{slide:L13-19|Cdks are only active when bound to cyclins.}}

{{fig:cc_cdk_cyclin}}

### Transition points and cyclin classes

:::key
- Three key transitions: G1/S (Start, the restriction point), G2/M, and metaphase-to-anaphase
- G1/S asks: is the environment favorable? (growth factors, nutrients, cell size, DNA damage)
- G2/M asks: is all DNA replicated, is the environment favorable?
- Metaphase-to-anaphase asks: are all chromosomes attached to the spindle?
- Three classes: G1/S-cyclins, S-cyclins, M-cyclins; Cdk activity drives phosphorylation of the proteins that run each step
- Vertebrates: G1 = cyclin D + Cdk4/6, G1/S = cyclin E + Cdk2, S = cyclin A + Cdk2 (or Cdk1), M = cyclin B + Cdk1; fission yeast cdc2 = Cdk1
:::

The short version: three checkpoints, each pushed through by its own cyclin-Cdk.

The cycle only moves past three gates when the conditions are right:

| Transition | Asks | Then |
|---|---|---|
| G1/S (Start, restriction point) | Is the environment favorable? Growth factors, nutrients, cell size, DNA damage | Enter the cycle and go to S phase |
| G2/M | Is all DNA replicated? Is the environment favorable? | Enter mitosis |
| Metaphase-to-anaphase | Are all chromosomes attached to the spindle? | Trigger anaphase and go on to cytokinesis |

Each transition is pushed by a class of cyclin-Cdk: **G1/S-cyclins**, **S-cyclins** and **M-cyclins**. Rising Cdk activity changes which proteins are phosphorylated. At G2/M, that phosphorylation drives chromosome condensation, nuclear envelope breakdown and spindle assembly.

| Complex | Vertebrate cyclin | Cdk partner |
|---|---|---|
| G1-Cdk | Cyclin D | Cdk4, Cdk6 |
| G1/S-Cdk | Cyclin E | Cdk2 |
| S-Cdk | Cyclin A | Cdk2, Cdk1 |
| M-Cdk | Cyclin B | Cdk1 |

:::hook
Cyclins D, E, A, B through the cycle. B for the Big finish (mitosis).
:::

{{slide:L13-20|The three key transition points.}}
