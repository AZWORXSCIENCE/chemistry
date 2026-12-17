# Chemical Bonding

- **Concept ID:** `chemistry.fundamentals.chemical-bonding`
- **Version:** `0.1.0`
- **Validation Level:** `L0` (Preliminary Research Draft)
- **Prerequisites:** `chemistry.fundamentals.atomic-structure`, `chemistry.fundamentals.periodic-trends`

## 1. The Bonding Continuum: Ionic, Covalent, and Metallic Regimes

Chemical bonding lowers the total electronic and nuclear energy of interacting atoms relative to separated atoms (`zhao_frenking_2019`). Rather than forming disjoint categories, real chemical bonds span a continuous spectrum bounded by three idealized limiting models (`lewis_1916`, `pauling_1932`, `openstax_chem2e_2019`):

- **Ionic Bonding:** Idealized electrostatic attraction between oppositely charged cations and anions formed when atoms with large electronegativity differences interact. In the solid state, ionic compounds form extended three-dimensional crystal lattices stabilized by **lattice energy** rather than discrete neutral diatomic molecules (`pauling_1932`).
- **Covalent Bonding:** Defined by IUPAC (`iupac_goldbook_2025`, term `C01384`) as a region of relatively high electron density between nuclei arising at least partly from electron sharing, yielding a directional attractive force and characteristic internuclear distance. Single, double, and triple bonds correspond to sharing 1, 2, or 3 electron pairs; in **coordinate (dative) covalent bonds**, both shared electrons originate formally from one donor atom (`zhao_frenking_2019`).
- **Metallic Bonding:** Valence electrons are delocalized across an extended three-dimensional lattice of positively charged metal ion cores. At the introductory level, this is visualized as a mobile electron sea (refined rigorously by quantum band theory), explaining metallic luster, malleability, and high electrical and thermal conductivity.

## 2. Lewis Structures, Formal Charge, and Resonance

**Lewis formulas** (`lewis_1916`, `iupac_goldbook_2025`, term `L03513`) represent valence electrons as localized bonding pairs (lines or dot pairs) and nonbonding **lone pairs** (dots). Many Period 2 main-group atoms tend to complete an **octet** of 8 valence electrons (hydrogen follows the duet rule of 2). To evaluate competing Lewis structures, chemists assign each atom a **formal charge**—a bookkeeping charge assuming perfectly equal sharing of bonding electrons:

$$q_f = V - N_{\mathrm{nb}} - \frac{1}{2} N_{\mathrm{b}}$$

where $V$ is the neutral atom's valence electron count, $N_{\mathrm{nb}}$ is its nonbonding electrons, and $N_{\mathrm{b}}$ is its bonding electrons. The sum of formal charges across all atoms equals the net charge of the species; preferred Lewis contributors minimize $|q_f|$ and place negative formal charges on more electronegative atoms.

- **Resonance:** When two or more valid Lewis structures share the same atomic connectivity (e.g., $\mathrm{O}_3$ or $\mathrm{CO}_3^{2-}$), the true quantum ground state is a single stationary **resonance hybrid** with delocalized electron density and equivalent intermediate bond orders—never a molecule flipping back and forth between structures (`pauling_1932`).
- **Octet Exceptions:** (1) Electron-deficient species (e.g., $\mathrm{BF}_3$); (2) odd-electron radicals (e.g., $\mathrm{NO}$); and (3) hypercoordinate Period 3+ compounds (e.g., $\mathrm{SF}_6$, $\mathrm{PF}_5$). Modern quantum analyses demonstrate that hypercoordinate main-group bonding arises from polar electrostatic and multicenter delocalized interactions rather than substantial valence d-orbital hybridization (`zhao_frenking_2019`).

## 3. Bond Polarity and Molecular Polarity

When two bonded atoms differ in electronegativity ($\Delta\chi = |\chi_A - \chi_B|$), shared electron density shifts toward the more electronegative atom, creating partial charges $+\delta$ and $-\delta$ and a **bond dipole moment**:

$$\mu = q\,r$$

expressed in SI units of coulomb-meters (C m) or the non-SI chemical unit **debye** (D), where $1\,\mathrm{D} = 10^{-21}/(c/\mathrm{m\,s}^{-1})\,\mathrm{C\,m} \approx 3.335\,640\,952 \times 10^{-30}\text{ C m}$ (`mohr_codata_2025`). Pauling proposed an empirical continuous estimate of fractional ionic character (`pauling_1932`):

$$f_{\mathrm{ionic}} = 1 - \exp\!\left(-\frac{1}{4}(\Delta\chi)^2\right)$$

As a rough classroom heuristic only, Δχ < 0.4 is described as predominantly nonpolar covalent, 0.4 ≤ Δχ < 1.7 as polar covalent, and Δχ ≥ 1.7 as predominantly ionic—yet exceptions exist (e.g., gaseous hydrogen fluoride exhibits a large electronegativity difference yet exists as a discrete polar covalent molecule rather than an ionic solid crystal).

**Hypothetical Worked Example (Bond Polarity & Dipole):** For a hypothetical heteronuclear bond between atoms with $\chi_A = 2.1$ and $\chi_B = 3.0$, $\Delta\chi = 0.9$, giving empirical ionic character $f_{\mathrm{ionic}} = 1 - \exp(-0.2025) \approx 0.1833$ (18.33%, polar covalent). If effective separated charge is $q = 0.20\,e$ at internuclear distance $r = 125.0\text{ pm}$, then $\mu = 4.005\,44 \times 10^{-30}\text{ C m} \approx 1.2008\text{ D}$.

**Molecular Polarity** is the three-dimensional vector sum of all individual bond dipoles and lone-pair contributions: $\vec{\mu}_{\mathrm{net}} = \sum_i \vec{\mu}_i$. Symmetrical molecules with polar bonds can be globally nonpolar (linear $\mathrm{CO}_2$, tetrahedral $\mathrm{CCl}_4$), whereas asymmetric geometries retain a nonzero net dipole (bent $\mathrm{H}_2\mathrm{O}$, trigonal pyramidal $\mathrm{NH}_3$) (`openstax_chem2e_2019`).

## 4. Molecular Geometry and Introductory VSEPR Theory

The **Valence Shell Electron Pair Repulsion (VSEPR)** model (`gillespie_nyholm_1957`, `gillespie_2008`) predicts local molecular shapes around a main-group central atom A by counting total valence electron domains—**steric number** $SN = m + n$ for formula $\mathrm{AX}_m\mathrm{E}_n$ ($m$ bonded ligands, $n$ lone pairs; multiple bonds count as one bonding domain). Because Pauli exclusion and Coulomb repulsion space electron domains as far apart as possible on a sphere, $SN$ determines the **electron-domain geometry**, while atomic positions alone define the **molecular geometry**:

| SN | Class | Electron-Domain Geometry | Molecular Geometry | Ideal Angle(s) |
| :---: | :---: | :--- | :--- | :--- |
| 2 | AX₂ | Linear | Linear | 180° |
| 3 | AX₃ / AX₂E | Trigonal planar | Trigonal planar / Bent | 120° / < 120° |
| 4 | AX₄ / AX₃E / AX₂E₂ | Tetrahedral | Tetrahedral / Trigonal pyramidal / Bent | 109.47° / < 109.5° / ≪ 109.5° |
| 5 | AX₅ / AX₄E / AX₃E₂ / AX₂E₃ | Trigonal bipyramidal | Trig. bipyr. / Seesaw / T-shaped / Linear | 90°, 120° (compressed for E) |
| 6 | AX₆ / AX₅E / AX₄E₂ | Octahedral | Octahedral / Square pyramidal / Square planar | 90° (< 90° for AX₅E) |

Because lone pairs occupy a wider angular domain than bonding pairs, repulsion follows LP–LP > LP–BP > BP–BP, compressing adjacent bond angles (e.g., $\mathrm{CH}_4$ at 109.47°, compressed in $\mathrm{NH}_3$ due to one lone pair, and compressed further to 104.5° in $\mathrm{H}_2\mathrm{O}$ with two lone pairs) and placing lone pairs preferentially in equatorial sites of trigonal bipyramids (`gillespie_2008`).

## 5. Intermolecular Forces (IMFs)

**Intermolecular forces** act *between* separate molecules or ions and govern boiling points, phase transitions, and solubility, while generally being much weaker than intramolecular covalent bonds (`openstax_chem2e_2019`):

1. **London Dispersion Forces:** Instantaneous quantum fluctuations in electron density create transient dipoles that induce complementary dipoles in neighbors. Present between *all* atoms and molecules; strength increases with electron count, polarizability, and surface contact area (`iupac_goldbook_2025`, term `V06597`).
2. **Dipole–Dipole Interactions:** Electrostatic alignment between permanent molecular dipoles (a component of van der Waals forces).
3. **Hydrogen Bonding (`arunan_iupac_2011`, `iupac_goldbook_2025`, term `H02899`):** Defined by IUPAC (2011) as an attractive, directional interaction $\mathrm{X-H\cdots Y-Z}$ between a hydrogen atom covalently bound to a more electronegative donor X and an electron-rich acceptor Y (typically lone pairs on N, O, F or π systems), combining electrostatics, polarization, dispersion, and partial covalent charge transfer.
4. **Ion–Dipole Interactions:** Strong electrostatic attraction between ions and polar solvent dipoles, central to ionic solvation.

## 6. Assumptions, Misconceptions, and Limitations of Simplified Models

- **Lewis structures fail on delocalized and open-shell electronic states:** They predict $\mathrm{O}_2$ to be diamagnetic (all electrons paired), contradicting its experimentally observed paramagnetism explained by Molecular Orbital (MO) theory.
- **VSEPR fails when atomic cores are non-spherical or relativistic effects dominate:** Transition-metal complexes (e.g., d⁸ square-planar complexes), stereochemically inactive heavy p-block lone pairs, and bent heavy alkaline-earth dihalides require ligand-field or quantum-chemical treatments (`gillespie_2008`, `zhao_frenking_2019`).
- **Misconception:** Boiling water breaks covalent O–H bonds. **Correction:** Phase transitions overcome intermolecular hydrogen bonds and van der Waals forces while preserving intact $\mathrm{H}_2\mathrm{O}$ molecules.
- **Explicit Assumptions:** Point-charge dipole moments approximate continuous electron density as discrete separated charges; VSEPR assumes a spherical main-group atomic core.
