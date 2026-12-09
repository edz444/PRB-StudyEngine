## Lecture 14: cell cycle II, switching on M-Cdk and running mitosis {#l14}

:::story
Chapter 14. Lecture 13 found the engine (Cdk) and its key (cyclin). This lecture adds the lock and safety catch on the engine, then follows M-Cdk through mitosis until APC/C shreds the key and the cell exits. Watch for the destroy-to-control idea again (L9, L11) and positive feedback (L4).
:::

### The big picture in one paragraph

A cyclin key in the Cdk engine isn't enough. M-Cdk also carries two phosphates: a good one that switches it on and a bad one that holds it off. The cell builds up a stockpile of held-off M-Cdk in G2, then removes the bad phosphate all at once with positive feedback, so mitosis starts like a switch. Active M-Cdk phosphorylates the machines of mitosis: condensin, lamins, spindle motors, kinetochores. Once every chromosome is pulled from both sides, APC/C destroys securin so the sisters separate, then destroys cyclin so the cell can leave mitosis.

:::hook
Load, lock, release, run, shred.
:::

{{fig:mitosis_roadmap}}

### Two phosphates on M-Cdk: Wee1, CAK and Cdc25

:::key
- Cyclin binding is not enough to activate M-Cdk
- Wee1 (tyrosine kinase) adds an inhibitory phosphate on a Tyr in the roof of the active site
- CAK (Cdk-activating kinase) adds an activating phosphate on a Thr
- Cdc25 (phosphatase) removes the inhibitory phosphate, and only then is M-Cdk active
- No Wee1 or extra Cdc25: early mitosis, small (wee) cells; extra Wee1 or no Cdc25: long cells
:::

The short version: the Cdk has a brake phosphate (from Wee1) and a go phosphate (from CAK), and Cdc25 releases the brake.

The fission yeast hints came from size mutants. Cells missing **Wee1**, or with too much **Cdc25**, enter mitosis early and divide small, which is where the "wee" name comes from. Cells with too much Wee1, or no Cdc25, wait too long and grow elongated.

Step by step:

1. Cyclin binds the Cdk.
2. **Wee1**, a tyrosine kinase, phosphorylates a tyrosine in the roof of the active site. This phosphate inhibits.
3. **CAK** (Cdk-activating kinase) phosphorylates a threonine. This phosphate activates.
4. The complex stays off until **Cdc25**, a phosphatase, removes the inhibitory tyrosine phosphate.

Structurally, cyclin binding and the activating phosphate move a flap called the **T-loop** out of the active site so substrates can bind.

:::trap
Two phosphates, opposite effects. Phosphorylated doesn't mean on: the Wee1 phosphate is the brake.
:::

:::trap
The wee phenotype comes from losing Wee1, not from too much of it.
:::

{{slide:L14-2|Wee1, CAK and Cdc25 control M-Cdk.}}

{{fig:mcdk_switch}}

### Undoing Cdk phosphates: PP2A

:::key
- Proteins phosphorylated by Cdks must be dephosphorylated later
- PP2A is the key phosphatase for Cdk substrates
- M-Cdk switches PP2A off during mitosis (through endosulfine-alpha and its B55 subunit)
:::

The short version: the Cdk writes phosphates and PP2A erases them, so M-Cdk turns PP2A off while it needs the phosphates to stay.

{{slide:L14-4|PP2A activity is controlled by M-Cdk.}}

{{fig:pp2a_eraser}}

### Getting ready in interphase: cohesin and the M-Cdk stockpile

:::key
- Cohesin, a 4-subunit ring with SMC proteins, glues sister chromatids together as DNA is copied in S phase
- M-cyclin transcription rises through interphase, so by the end of G2 there is a stockpile of inactive M-Cdk
- Active M-Cdk activates Cdc25 and inhibits Wee1: positive feedback makes activation rapid and irreversible
- S-Cdk may partly activate Cdc25 first to start the loop
:::

The short version: the sisters are tied together, the engines are built and waiting, and positive feedback flips them all on at once.

**Cohesin** is loaded along each chromatid during S phase, so every chromosome ends up as two sister chromatids held together along their length. Its ring of four subunits, including two **SMC** (structural maintenance of chromosomes) proteins, is thought to surround both sisters.

{{fig:cohesin_condensin}}

Meanwhile M-cyclin builds up through interphase, and the M-Cdks it forms are held off by the Wee1 phosphate. At G2/M a little active M-Cdk activates more Cdc25 and suppresses Wee1, which makes more active M-Cdk. That loop makes the switch fast and one-way.

:::hook
A snowball: M-Cdk helps make more M-Cdk.
:::

{{slide:L14-6|Positive feedback makes M-Cdk activation switch-like.}}

### What M-Cdk does in early mitosis

:::key
- Condensin (5 subunits, 2 SMC) uses ATP to coil and condense chromosomes; M-Cdk phosphorylation stimulates it
- Resolution separates sisters into distinct units, removing some cohesin from the arms
- M-Cdk phosphorylates nuclear lamins, so the nuclear envelope breaks down
- M-Cdk phosphorylates kinesin-5, which pushes the centrosomes apart to build the spindle
- About 200 Cdk1 targets are known in budding yeast
:::

The short version: M-Cdk packs the chromosomes, opens the nucleus and builds the spindle.

{{fig:early_mitosis_jobs}}

**Condensin** packs each chromosome tightly. **Nuclear lamins** are intermediate filaments lining the inside of the nuclear envelope; phosphorylated, the meshwork falls apart.

Four kinds of motors build the spindle:

| Motor | Moves toward | Job |
|---|---|---|
| Dynein | Minus end | Pulls on astral microtubules |
| Kinesin-14 | Minus end | Crosslinks microtubules and pulls the poles together |
| Kinesin-4/10 | Plus end | Sits on chromosomes |
| Kinesin-5 | Plus end (two motor heads) | Pushes the poles apart; activated by M-Cdk |

:::trap
Cohesin glues the sisters (4 subunits). Condensin packs each chromosome (5 subunits).
:::

:::nancy
She writes "not to be confused with the ECM protein laminin!" Plain version: nuclear lamins line the nucleus; laminin (L2) sits in the basal lamina.
:::

{{slide:L14-9|M-Cdk phosphorylates nuclear lamins.}}

### Kinetochores and getting every chromosome attached correctly

:::key
- Kinetochores on each sister grab spindle microtubules by search and capture
- Over 100 proteins; outer kinetochore assembles at mitosis when M-Cdk phosphorylates it
- Wrong attachment = low tension = unstable; bi-orientation = high tension = stable
- Without tension, Aurora-B phosphorylates Ndc80 and loosens its grip; tension pulls Ndc80 out of reach, a phosphatase removes the phosphate, the grip holds
- The second safety check is the spindle assembly checkpoint (Lecture 15)
:::

The short version: a chromosome is only correctly attached when it is pulled from both sides, and tension is the signal.

The **kinetochore** is the hook on each chromatid, built on the centromere. Microtubules grow and shrink until they hit one (search and capture).

When both sisters are pulled toward opposite poles (bi-orientation), cohesin holding them together creates tension. **Aurora-B** kinase sits at the inner kinetochore and phosphorylates the microtubule-binding **Ndc80** complex, weakening its grip. With no tension, Aurora-B can reach Ndc80, so wrong attachments keep letting go. With tension, Ndc80 is stretched away from Aurora-B, a phosphatase removes the phosphate, and the attachment becomes strong.

:::hook
Aurora-B is the bouncer that kicks off bad grips. Tension pulls the good grips out of its reach.
:::

{{slide:L14-16|Tension stabilizes microtubule binding to kinetochores.}}

{{fig:kinetochore_tension}}

### Anaphase: APC/C, securin and separase

:::key
- APC/C is a ubiquitin ligase (11 to 13 proteins) that tags proteins for destruction
- With Cdc20, APC/C destroys securin, freeing separase, which cuts cohesin, so sisters separate
- Cdc20 rises before mitosis, and M-Cdk phosphorylation of APC/C helps Cdc20 bind
- APC/C-Cdc20 also destroys S and M cyclins, which carry a 9-residue destruction box; G1 cyclins have none
:::

The short version: APC/C shreds securin, which frees the scissors (separase) that cut the cohesin glue.

Step by step:

1. All kinetochores are attached.
2. APC/C, with its specificity factor **Cdc20**, polyubiquitinates **securin**.
3. Securin is destroyed by the proteasome.
4. **Separase**, which securin was holding off, is now active.
5. Separase cuts cohesin, and the sisters move to opposite poles (anaphase).

APC/C-Cdc20 also targets **mitotic cyclins** by their **destruction box**, a 9-amino-acid sequence near the N-terminus.

:::trap
APC/C doesn't cut cohesin. It destroys securin; separase cuts cohesin.
:::

{{slide:L14-19|APC/C destroys securin, separase cleaves cohesin.}}

{{fig:anaphase_trigger}}

### Exiting mitosis: Cdh1, Cdc14 and cyclin destruction

:::key
- In late anaphase Cdh1 replaces Cdc20 and keeps APC/C destroying mitotic cyclins into early G1
- Cdk phosphorylation blocks Cdh1; when M-Cdk falls, the phosphatase Cdc14 dephosphorylates and activates Cdh1
- Exit = spindle disassembly, chromosome decondensation, nuclear envelope re-formation; PP2A dephosphorylates M-Cdk targets
- Non-degradable cyclin B keeps MPF high and the extract stuck in mitosis
- Cytokinesis: an actin-myosin contractile ring pinches the cell in two
:::

The short version: to leave mitosis the cyclin must be destroyed, and phosphatases undo everything M-Cdk did.

**Cdh1** is a second APC/C activator. It's kept off by Cdk phosphorylation, so it only takes over in late anaphase, when M-Cdk is falling and the phosphatase **Cdc14** removes those phosphates. Cdh1-APC/C keeps mitotic cyclin levels low into G1.

The key experiment: egg extract given a cyclin B mRNA that can't be degraded keeps high MPF activity and never leaves mitosis. Cyclin destruction is required for exit.

:::trap
Predict-the-result: a cyclin lacking its destruction box gives the same stuck-in-mitosis result.
:::

:::hook
Cdc20 starts the shredding; Cdh1 finishes it.
:::

{{slide:L14-22|Degradation of cyclin is necessary for exit from mitosis.}}

{{fig:mitosis_exit}}
