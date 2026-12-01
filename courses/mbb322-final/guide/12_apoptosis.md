## Lecture 12: apoptosis, programmed cell death {#l12}

:::story
Chapter 12. Lecture 9 said tumors come from too much division. This lecture adds the other half: too little death. You'll reuse a lot: PS flipping from L1, BMPs and dominant negatives from L11, mitochondria, PIP3 and PH domains from L4 and L8, and RTKs and cytokine receptors from L8 and L10.
:::

### The big picture in one paragraph

A tissue keeps the right number of cells like a bathtub keeps its water level: division is the tap, apoptosis is the drain. Apoptosis is a tidy suicide program. The cell switches on a demolition crew of proteases called caspases, packs itself into sealed pieces, and flags itself to be eaten, all without spilling anything. The rest of the lecture is about how that crew is kept locked up in healthy cells, and the two ways it gets released: from inside, through the mitochondria (intrinsic), or from outside, through death receptors (extrinsic).

:::hook
Tap and drain. Cancer can open the tap (L9 to L11) or plug the drain (this lecture).
:::

### What apoptosis is and why we need it

:::key
- Apoptosis = programmed cell death: a suicide program carried out by proteases called caspases
- Less death can cause a tumor just like more division
- Normal jobs: remove self-reactive T and B cells, match neuron numbers to targets, sculpt fingers and toes, remove damaged cells
:::

The short version: apoptosis is a cell killing itself on purpose, neatly, because the body needs it gone.

**Apoptosis** is a form of programmed cell death in which a "suicide" program is switched on inside the cell, leading to rapid death carried out by **caspases** (proteases, meaning enzymes that cut other proteins).

It happens all the time in healthy bodies:

- In the immune system, most new T and B cells that would attack your own body are killed this way.
- In the developing nervous system, neurons are made in excess. The ones that don't connect to a target die, so the numbers match.
- In the developing hand and foot, the cells between the digits die, separating the fingers and toes.
- Cells with damage they can't repair, like broken DNA, kill themselves rather than risk passing it on.

{{slide:L12-1|Both more division and less death can push a tissue toward a tumor.}}

### Sculpting digits: BMPs and the webbed chicken

:::key
- BMPs (TGFβ-family signals) in the cells between the digits trigger apoptosis
- A dominant negative BMP type 1 receptor blocks the signal, so a chicken grows webbed feet
- Ducks don't make BMPs between their toes, so they keep the webbing
:::

The short version: a BMP signal tells the webbing cells to die. Block the signal and the web stays.

BMPs are part of the TGFβ family from Lecture 11. During development they are made in the cells between the digits and trigger those cells to die.

A **dominant negative** is a broken version of a protein that jams the normal one, so it knocks a pathway down even though the normal gene is still there. Expressing a dominant negative BMP type 1 receptor in a chicken foot blocks BMP signaling, the webbing cells don't die, and you get a webbed chicken foot.

Ducks do the same experiment naturally: they don't make BMPs between their toes, so they have webbed feet.

:::she
She called this "just a really cool example." The logic is the exam point: block the death signal, keep the cells.
:::

{{slide:L12-2|Normal chicken foot vs one with a dominant negative BMP receptor.}}

### What an apoptotic cell looks like, and how it differs from necrosis

:::key
- Three kinds of proteins: killer (start it), destruction (cut DNA and proteins), engulfment (get eaten)
- The cell shrinks, condenses its chromatin, breaks up its nucleus and buds into pieces, but never bursts
- PS flips to the outer leaflet as an "eat me" signal
- Necrosis is death from injury: the cell swells, bursts and causes inflammation
:::

The short version: apoptosis packs the cell into sealed bags; necrosis makes it explode.

Apoptosis needs three kinds of proteins: **killer** proteins that start the process, **destruction** proteins that digest DNA and proteins, and **engulfment** proteins that let the dying cell be eaten (phagocytosed) by cells like macrophages.

Step by step, the cell shrinks and its surface wrinkles, the chromatin condenses, the nuclear envelope breaks down and the nucleus fragments, and pieces bud off into **apoptotic bodies**. The membrane stays intact the whole time.

**Phosphatidylserine (PS)** normally sits on the inner leaflet of the plasma membrane (Lecture 1). In apoptosis it is flipped to the outer leaflet, where it acts as an "eat me" signal for phagocytes.

Because nothing spills, apoptosis causes no inflammation. **Necrosis** is different: cells killed by injury swell, rupture and dump their contents into the tissue, which damages neighbours and causes inflammation.

:::hook
Apoptosis = a sealed garbage bag. Necrosis = a burst water balloon.
:::

:::trap
If a question says the contents spilled and caused inflammation, the answer is necrosis.
:::

{{slide:L12-3|The features of a cell undergoing apoptosis, and necrosis for comparison.}}

### Seeing apoptosis: DNA ladders and TUNEL

:::key
- CAD (caspase-activated DNase) is held off by its inhibitor ICAD
- Caspases cut ICAD, and CAD cuts DNA between nucleosomes, giving a "ladder" on a gel
- TUNEL: the enzyme TdT adds labelled dUTP to the 3' OH ends of cut DNA; biotin is detected with fluorescent streptavidin
- DAPI marks all nuclei; TUNEL marks the dying cells
:::

The short version: apoptotic cells chop their DNA into neat pieces, and both a gel and a stain can see the cuts.

In a healthy cell the DNA-cutting enzyme **CAD** (caspase-activated DNase) is kept off because it is bound to its inhibitor, **ICAD**. When caspases switch on, they cut ICAD, and CAD is free to enter the nucleus.

DNA is wrapped around histones like thread on spools (nucleosomes). CAD can only reach the bare linker DNA between spools, so it cuts the DNA into pieces that are multiples of one spool length. On a gel that gives evenly spaced bands, a **ladder**. DNA from a healthy cell stays as one big band near the top.

**TUNEL staining** (terminal deoxynucleotidyl transferase dUTP nick end labeling) uses an enzyme, TdT, that adds a labelled dUTP to every free 3' OH end of cut DNA. The dUTP carries **biotin**, a small tag. **Streptavidin** grabs biotin very tightly, so fluorescent streptavidin makes every dying cell glow. In pictures, blue **DAPI** shows all the nuclei and green TUNEL shows which ones are dying. Drug studies use this to test whether a treatment makes cancer cells die.

:::hook
ICAD is the handcuffs on CAD. TUNEL = tag the nicked ends.
:::

:::nancy
Her slide spells the enzyme "TnT" and the textbook says "TdT". Plain version: same enzyme, terminal deoxynucleotidyl transferase.
:::

{{slide:L12-4|Caspase cuts ICAD, CAD is freed and cuts DNA between nucleosomes, giving a ladder.}}

### What worms taught us: the CED genes and Bcl-2

:::key
- C. elegans makes 1090 cells and exactly 131 die
- ced-3, ced-4 and egl-1 mutants: no cell death, so these genes promote death
- ced-9 mutants: embryos die from too much death, so ced-9 inhibits death
- Human Bcl-2 is the CED-9 homolog; overexpressed in B cell lymphoma, it keeps cancer cells alive
- ced-3; ced-9 double mutant: no death, so ced-3 acts downstream of ced-9
:::

The short version: worm genetics found the killers and the brake, and the human brake turned out to be a cancer gene.

In the worm *C. elegans* every cell's family tree is known. A hermaphrodite makes **1090** cells and exactly **131** of them die by apoptosis. Dying worm cells round up and look like little shiny buttons.

Genetic screens found mutants that changed this:

- **ced-3, ced-4 and egl-1** mutants have no apoptosis. If breaking a gene stops death, its normal job is to promote death.
- **ced-9** mutants die as embryos from massive cell death. Its normal job is to inhibit apoptosis: it is the brake.

The first human apoptosis gene, **Bcl-2** (named for B cell lymphoma 2), came from a cancer where a chromosome rearrangement overexpresses it, so cancer cells survive when they should die. Bcl-2 turned out to be the human version of CED-9. Too much brake on death acts like an oncogene.

Double mutants put the genes in order. ced-9 alone kills everything, but a ced-3; ced-9 double mutant has no death at all. The executioner ced-3 must act after (downstream of) ced-9, because without ced-3 the death can't happen even with the brake gone.

| Worm | Mammal | Job |
|---|---|---|
| EGL-1 | BH3-only proteins | Death signal |
| CED-9 | Bcl-2 | Brake |
| CED-4 | Apaf1 | Platform that activates the caspase |
| CED-3 | Caspase-9 | The caspase |

:::hook
3 is the cutter, 4 is the platform, 9 is the brake.
:::

:::trap
In a double mutant, the result looks like the mutant of the gene that acts later in the pathway.
:::

{{slide:L12-8|The core pathway in worms and mammals.}}

### Caspases: the demolition crew

:::key
- Caspases have a cysteine in the active site and cut after aspartate
- Made as inactive procaspases
- Initiator caspases are activated by being brought together (dimerization and cross-cleavage)
- One initiator activates many executioner caspases: amplification and a point of no return
:::

The short version: caspases are knives kept in sheaths, and once the first one is drawn it draws all the others.

The name explains the enzyme: **c**ysteine at the active site, cuts after **asp**artate, prote**ase**.

Caspases are made as inactive **procaspases**, so a healthy cell doesn't cut itself up. When a death signal arrives, an adaptor complex pulls initiator procaspases close together. Packed together, they cut each other (cross-cleavage), drop their prodomains, and become active.

An active **initiator caspase** then cuts and activates many **executioner caspases**, which cut hundreds of cell proteins. Like a signaling cascade, the signal amplifies, and there's no going back.

:::she
She stressed that once the first caspase is activated, the cascade is a point of no return.
:::

{{slide:L12-9|Initiator caspase activation by dimerization and cross-cleavage.}}

### What executioner caspases cut

:::key
- ICAD, freeing CAD to cut DNA
- Nuclear lamins, so the nucleus collapses; actin-binding proteins, so the membrane blebs
- PARP-1, a DNA repair enzyme, so the cell doesn't fight back
- ROCK1 and PAK, which become always on; the flippase (off) and scramblase (on), so PS moves out
:::

The short version: caspases cut the cell's handcuffs, frame, repair crew and lipid tidy-up crew.

1. **ICAD**, which releases CAD to chop DNA.
2. **Structural proteins.** Nuclear lamins line the inside of the nuclear envelope; cutting them makes the nucleus shrink and break apart. Cutting actin-binding proteins like gelsolin and spectrin collapses the scaffold under the membrane, so it bubbles out into blebs.
3. **PARP-1**, which spots and repairs broken DNA. There's no point repairing DNA that CAD is cutting on purpose.
4. **Kinases and lipid movers.** Cutting off the regulatory domains of ROCK1 and PAK locks them always on, which makes the cell contract. Caspases inactivate the **flippase** that keeps PS inside and activate the **scramblase** that mixes lipids both ways, so PS ends up outside.

:::trap
Caspase cleavage doesn't always switch a protein off. For ROCK1, PAK and the scramblase it switches them on.
:::

:::trap
Inactivating the flippase alone isn't enough, because lipids flip by themselves very slowly. The scramblase is needed too.
:::

{{slide:L12-12|Caspases turn the flippase off and the scramblase on, so PS reaches the outer leaflet.}}

### Turning the caspase on in worms: EGL-1, CED-9, CED-4, CED-3

:::key
- CED-9 sits on the outer mitochondrial membrane holding a CED-4 dimer
- In doomed cells egl-1 is transcribed; EGL-1 knocks CED-4 off CED-9
- Free CED-4 forms a tetramer that activates CED-3
- egl-1 = egg-laying defective: wrongly killing the HSN neurons stops egg laying
:::

The short version: EGL-1 kicks CED-4 free, CED-4 builds a platform, and the platform turns on CED-3.

1. CED-9 (the brake) sits on the cytosolic face of the outer mitochondrial membrane, holding a CED-4 dimer.
2. In a cell programmed to die, the **egl-1** gene is transcribed. EGL-1 protein knocks CED-4 off CED-9.
3. Free CED-4 dimers join into a tetramer.
4. The tetramer converts inactive CED-3 into active CED-3, which starts cutting.

egl-1 stands for egg-laying defective. The first egl-1 mutations wrongly killed the two hermaphrodite-specific neurons (HSNs), which run the egg-laying muscles and normally die only in males. Without them, embryos pile up inside the worm.

{{slide:L12-13|EGL-1 frees CED-4 from CED-9 on the mitochondrion.}}

### The mammalian intrinsic pathway: cytochrome c and the apoptosome

:::key
- Cytochrome c leaves the mitochondria and binds Apaf1 (the CED-4 version)
- Seven Apaf1s form the apoptosome, which recruits and activates procaspase-9 through CARD domains
- Caspase-9 then activates the executioner caspases
:::

The short version: when mitochondria leak cytochrome c, it builds a wheel that switches on caspase-9.

In mammals the mitochondria play the key role. Cytochrome c normally lives between the mitochondrial membranes, working in the electron transport chain. When apoptosis is triggered, it is released into the cytosol and binds **Apaf1** (apoptotic protease activating factor 1, the CED-4 version). Seven Apaf1s assemble into a wheel called the **apoptosome**. Its **CARD** domains (caspase recruitment domains) pull in procaspase-9, which becomes active and switches on the executioner caspases.

:::nancy
Her slide writes "APF 1". Plain version: Apaf1.
:::

:::hook
Cytochrome c out = alarm on. Seven spokes on the human wheel.
:::

{{slide:L12-14|Cytochrome c release and the apoptosome.}}

### The Bcl-2 family: a tug-of-war on the mitochondria

:::key
- Bcl-2 proteins control MOMP (mitochondrial outer membrane permeabilization), the release of cytochrome c
- Anti-apoptotic (Bcl-2, Bcl-xL) bind and block Bax and Bak
- Bax and Bak oligomerize and punch pores
- BH3-only proteins (Bim, Bid, Puma, Bad) sense stress and bind the groove on anti-apoptotic proteins, freeing Bax and Bak
:::

The short version: guards, hole-punchers and alarms fight over whether the mitochondria leak.

The Bcl-2 family decides whether cytochrome c gets out. Opening the outer mitochondrial membrane is called **MOMP**. Three classes fight a tug-of-war:

| Class | Members | Job |
|---|---|---|
| Anti-apoptotic (guards) | Bcl-2, Bcl-xL | Sit on the outer mitochondrial membrane and bind Bax and Bak so no pores form |
| Pro-apoptotic effectors (hole-punchers) | Bax, Bak | Oligomerize and form pores that release cytochrome c |
| Pro-apoptotic BH3-only (alarms) | Bim, Bid, Puma, Bad | Sense DNA damage or starvation; their BH3 domain binds a groove on the guards and blocks them |

Overexpressing Bcl-2 in cultured cells prevents apoptosis by blocking cytochrome c release.

:::trap
BH3-only proteins promote death mostly by inhibiting the anti-apoptotic proteins, a double negative.
:::

{{slide:L12-17|The three classes of Bcl-2 family proteins.}}

### IAPs: a backup brake

:::key
- IAPs (inhibitors of apoptosis) bind and inhibit caspases; first found in baculoviruses
- Anti-IAPs remove them: SMAC/DIABLO in mammals (released from mitochondria with cytochrome c); Reaper, Grim and Hid in flies
:::

The short version: even active caspases get mopped up by IAPs, unless the cell also releases the anti-IAPs.

IAPs catch any caspase activated by accident. When a cell really needs to die, the IAP brake has to come off too. In mammals, **SMAC/DIABLO** is released from the leaky mitochondria along with cytochrome c and blocks the IAPs.

:::hook
SMAC smacks the IAPs off.
:::

### Survival factors and the PI-3 kinase/Akt pathway

:::key
- Cells need survival (trophic) factors; without them the default is apoptosis
- Survival factors work by making more anti-apoptotic Bcl-2 proteins or inactivating BH3-only proteins like Bad
- Through RTKs and cytokine receptors they recruit PI-3 kinase, which makes PIP3 (PI(3,4,5)P3)
- PIP3 docks PH-domain kinases PDK1 and Akt; Akt phosphorylates and inactivates Bad
- PTEN removes the 3-phosphate from PIP3; it is a tumor suppressor deleted in many cancers
:::

The short version: "stay alive" signals switch on Akt, Akt silences the alarm Bad, and PTEN is the off switch for the whole thing.

Neurons are made in excess and compete for survival factors released by their target. The ones that don't get enough die.

Survival factors block apoptosis in two ways: more guards (more anti-apoptotic Bcl-2 made) or fewer alarms (BH3-only proteins inactivated).

Many survival factors act through RTKs and cytokine receptors (Lectures 8 and 10), which recruit **PI-3 kinase** to the membrane. PI-3 kinase phosphorylates inositol phospholipids at the 3 position, making **PIP3**, a docking site for proteins with **PH domains** (Lecture 4). Two Ser/Thr kinases with PH domains, **PDK1** and **Akt**, land there, and PDK1 helps activate Akt.

**Akt** phosphorylates and inactivates pro-apoptotic proteins such as **Bad**. Phosphorylated Bad can't block the guards, so Bcl-2 keeps Bax and Bak quiet and the cell survives. Without the survival factor, Bad isn't phosphorylated, it ties up the guards, Bax and Bak punch holes, cytochrome c leaks, and caspase-9 switches on.

**PTEN** is a phosphatase that removes the 3-phosphate from PIP3, turning the pathway down. It is a tumor suppressor: deleted in many cancers, which leaves Akt survival signaling stuck on.

:::trap
PIP3 is not cut by PLC. PLC cuts PIP2 into IP3 and DAG (Lecture 5).
:::

:::trap
Phosphorylated Bad is off. A phosphate doesn't mean active.
:::

{{slide:L12-27|PI-3 kinase, PDK1 and Akt; Akt inactivates Bad.}}

### The extrinsic pathway: death receptors

:::key
- Death ligands like TNFα (from macrophages) or Fas ligand (on killer T cells) bind death receptors on the target
- Receptors cluster, recruit the adaptor FADD, and activate initiator caspase-8
- Caspase-8 activates the executioner caspases
- Extrinsic uses caspase-8; intrinsic uses caspase-9
:::

The short version: a killer cell can order another cell to die from the outside.

1. A death ligand, such as TNFα secreted by macrophages or Fas ligand on cytotoxic T cells, binds a death receptor on the target cell.
2. The receptors cluster and recruit adaptor proteins (FADD), which pull procaspase-8 molecules together.
3. Procaspase-8 activates by dimerization and cross-cleavage.
4. Caspase-8 activates the executioner caspases.

The two pathways meet at the executioners: withdrawal of survival factors leads through the mitochondria to caspase-9 (intrinsic), and death signals lead through death receptors to caspase-8 (extrinsic).

:::hook
Extrinsic 8, intrinsic 9.
:::

:::nancy
Her slide says "Fas secreted by cytotoxic T cells." Plain version: Fas ligand on the T cell binds the Fas receptor on the target.
:::

{{slide:L12-30|The extrinsic pathway: Fas ligand, death receptor, FADD and caspase-8.}}
