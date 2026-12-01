# Image occlusion for Lectures 1-4 (engine/anki/io_slides.py).
# SLIDES: her real slide figures; label boxes come from tesseract OCR of the slide at 220 dpi.
#   slide id: dict(lec, title, crop (fractions x0, y0, x1, y1), targets [(answer, [phrases])], hide [phrases covered but not asked])
# SVG: the guide's own diagrams; label boxes come from io/lines.json (engine/tools/io_lines.js).
#   diagram id: (lec, title, [(answer, [exact text lines])])
SLIDES = {
 'L3-3': dict(lec=3, title='Summary of cell junctions in epithelial cells', crop=(0.0, 0.12, 1.0, 0.95),
   targets=[('Tight junction: seals the gap between epithelial cells', ['tight junction seals gap between']),
            ('Adherens junction: connects actin bundles cell to cell', ['adherens junction connects actin']),
            ('Desmosome: connects intermediate filaments cell to cell', ['desmosome connects intermediate']),
            ('Gap junction: lets small water-soluble molecules pass', ['gap junction allows the passage']),
            ('Hemidesmosome: anchors intermediate filaments to the matrix', ['hemidesmosome anchors intermediate']),
            ('Actin-linked cell-matrix junction: anchors actin to the matrix', ['actin-linked'])],
   hide=['TIGHT JUNCTION', 'CHANNEL-FORMING', 'JUNCTION', 'CELL—CELL', 'ANCHORING JUNCTIONS', 'ANCHORING JUNCTIONS']),
 'L2-31': dict(lec=2, title='Integrins link the ECM to the cytoskeleton', crop=(0.0, 0.13, 0.52, 1.0),
   targets=[('Extracellular matrix protein', ['extracellular matrix protein']), ('α subunit of active integrin', ['a subunit of active']),
            ('β subunit of active integrin', ['B subunit of active']), ('Talin', ['talin']), ('Vinculin', ['vinculin']), ('Actin filament', ['actin filament'])],
   hide=['integrin', 'integrin']),
 'L4-13': dict(lec=4, title='The GTPase switch', crop=(0.0, 0.52, 0.40, 1.0),
   targets=[('GAPs (and RGSs) speed GTP hydrolysis: turn OFF', ['GAPs']), ('GEFs swap GDP for GTP: turn ON', ['GEFs']), ('GDIs hold the GTPase off', ['GDis'])],
   hide=['RGSs']),
 'L1-27': dict(lec=1, title='Proteins interact with the membrane in three ways', crop=(0.0, 0.13, 1.0, 1.0),
   targets=[('Integral membrane proteins', ['Integral membrane proteins']), ('Lipid-anchored proteins', ['Lipid anchored proteins']),
            ('Peripheral membrane proteins', ['Peripheral membrane proteins'])],
   hide=['Lipid-anch', 'Peripheral membrane protein', 'Integral membrane protein', 'Lipid-', 'Peripheral', 'protein']),
 'L4-24': dict(lec=4, title='Three classes of cell-surface receptors', crop=(0.0, 0.12, 1.0, 1.0),
   targets=[('Ion-channel-coupled receptors', ['ION-CHANNEL-COUPLED RECEPTORS']), ('G-protein-coupled receptors', ['G-PROTEIN-COUPLED RECEPTORS']),
            ('Enzyme-coupled receptors', ['ENZYME-COUPLED RECEPTORS'])], hide=[]),
 'L1-20': dict(lec=1, title='How lipids move in a membrane', crop=(0.0, 0.14, 0.5, 0.75),
   targets=[('Lateral diffusion (fast)', ['lateral diffusion']), ('Flip-flop (rarely occurs)', ['flip-flop']), ('Rotation', ['rotation'])], hide=['(rarely', 'occurs)']),
}
SVG = {
 'm5': (1, 'Ways proteins sit in a membrane', [('Integral (one helix)', ['integral', '(1 helix)']), ('7-pass (GPCR)', ['7-pass', '(GPCR)']), ('β-barrel (pore)', ['β-barrel', '(pore)']),
        ('Peripheral (on top)', ['peripheral', '(on top)']), ('Acyl/prenyl anchors: INSIDE', ['acyl/prenyl', 'INSIDE']), ('GPI anchor: OUTSIDE', ['GPI', 'GPI OUTSIDE'])]),
 'm6': (2, 'Basal lamina and connective tissue', [('Basal lamina (thin mat under the sheet)', ['basal lamina (thin mat under the sheet)']), ('Fibroblast', ['fibroblast']),
        ('Collagen fibres', ['collagen fibres']), ('Proteoglycan gel', ['proteoglycan gel'])]),
 'm9': (2, 'Integrin off and on', [('BENT = OFF (low affinity)', ['BENT = OFF']), ('EXTENDED = ON (high affinity)', ['EXTENDED = ON']), ('Talin', ['talin']), ('Actin', ['actin']), ('ECM (RGD)', ['ECM (RGD)'])]),
 'm13': (4, 'The adrenaline chain', [('Adrenaline', ['adrenaline']), ('GPCR (7-pass)', ['GPCR (7-pass)']), ('Gαs', ['Gαs']), ('Adenylyl cyclase', ['adenylyl', 'cyclase']),
        ('cAMP', ['cAMP']), ('PKA', ['PKA']), ('Glycogen broken down', ['glycogen', 'broken down'])]),
}
