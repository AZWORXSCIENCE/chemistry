# Atomic Structure

- **Concept ID:** `chemistry.fundamentals.atomic-structure`
- **Version:** `0.1.0`
- **Validation Level:** `L0` (Preliminary Research Draft)
- **Prerequisite:** `physics.measurement.si-units`

## 1. Fundamental Atomic Architecture

An **atom** is the smallest constituent unit of a chemical element that retains the characteristic nuclear charge of that element. Modern atomic physics and chemistry establish that every atom consists of two contrasting spatial domains: a compact, positively charged central **nucleus** containing virtually all of the atom's mass, and a vastly larger surrounding region of negatively charged **electrons** governed by quantum mechanics (`rutherford_1911`, `schrodinger_1926`, `openstax_chem2e_2019`). Typical atomic dimensions lie on the scale of 10⁻¹⁰ m (roughly 100–500 pm in diameter), whereas nuclear dimensions are four to five orders of magnitude smaller (around 10⁻¹⁵–10⁻¹⁴ m), meaning the nucleus occupies a tiny fraction of the atomic volume while holding more than 99.9% of the atom's mass (`rutherford_1911`, `mohr_codata_2025`).

## 2. Protons, Neutrons, and Electrons

In non-nuclear chemical modeling, atoms are described in terms of three subatomic particles: **protons** (p⁺), **neutrons** (n⁰), and **electrons** (e⁻). Protons and neutrons reside in the nucleus and are collectively termed **nucleons**. Their recommended **CODATA 2022** physical properties are summarized below (`mohr_codata_2025`):

| Particle | Symbol | Electric Charge (C) | Relative Charge | Rest Mass (kg) | Rest Mass (u / Da) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Proton | p⁺ | +1.602 176 634 × 10⁻¹⁹ (exact) | +1 | 1.672 621 925 95(52) × 10⁻²⁷ | 1.007 276 466 5789(83) |
| Neutron | n⁰ | 0 | 0 | 1.674 927 500 56(85) × 10⁻²⁷ | 1.008 664 916 06(40) |
| Electron | e⁻ | −1.602 176 634 × 10⁻¹⁹ (exact) | −1 | 9.109 383 7139(28) × 10⁻³¹ | 5.485 799 090 441(97) × 10⁻⁴ |

The **unified atomic mass unit** (symbol `u`, equivalently the **dalton**, symbol `Da`) is defined as one-twelfth of the rest mass of an unbound neutral carbon-12 atom in its nuclear and electronic ground state (`iupac_goldbook_2025`, `mohr_codata_2025`):

$$m_{\mathrm{u}} = 1\,\mathrm{u} = 1\,\mathrm{Da} = \frac{m_{\mathrm{a}}(^{12}\mathrm{C})}{12} = 1.660\,539\,068\,92(52) \times 10^{-27}\,\mathrm{kg}$$

Because the proton-to-electron mass ratio is 1836.152 673 426(32), electrons contribute negligibly to atomic mass yet govern chemical reactivity, spectral transitions, and interatomic bonding (`mohr_codata_2025`, `openstax_chem2e_2019`). A bound atom weighs slightly less than the sum of its separated free particles: for carbon-12, 6 protons + 6 neutrons + 6 electrons sum to approximately 12.098 940 u, exceeding 12 u by 0.098 940 u due to nuclear binding energy ($\Delta E = \Delta m\,c^2$) (`wang_ame2020_2021`).

## 3. Atomic Number, Mass Number, Nuclides, Isotopes, and Ions

A **nuclide** is an atomic species characterized by a specific proton number, neutron number, and nuclear energy state (`iupac_goldbook_2025`, term `N04257`). Standard IUPAC notation writes a nuclide or monatomic ion as ${}^{A}_{Z}\mathrm{E}^{q}$, where:

- **Atomic number ($Z$)** is the number of protons in the nucleus (`iupac_goldbook_2025`, term `A00499`). Every chemical element is uniquely identified by its integer $Z$ (currently 1 to 118).
- **Neutron number ($N$)** is the number of neutrons in the nucleus.
- **Mass number ($A$)** (nucleon number) is the total integer count of protons and neutrons (`iupac_goldbook_2025`, term `M03726`):

$$A = Z + N \quad \Longleftrightarrow \quad N = A - Z$$

- **Isotopes** are nuclides belonging to the same chemical element (identical $Z$) that differ in neutron number $N$ and therefore in mass number $A$ (`iupac_goldbook_2025`, term `I03331`). For example, $^{12}_{6}\mathrm{C}$ ($N=6$), $^{13}_{6}\mathrm{C}$ ($N=7$), and $^{14}_{6}\mathrm{C}$ ($N=8$) are isotopes of carbon. Because chemical behavior depends primarily on electronic structure controlled by $Z$, isotopes exhibit nearly identical chemistry, differing subtly in mass-dependent rates and physical properties.
- **Ions** (`iupac_goldbook_2025`, term `I03158`) arise when the number of electrons $N_e$ differs from the proton count $Z$ without altering the nucleus. The net electric charge is:

$$Q = (Z - N_e)\,e = q\,e$$

where $q = Z - N_e$ is the integer ionic charge number. Neutral atoms satisfy $N_e = Z$ ($q = 0$). **Cations** carry positive charge ($q > 0$, e.g., $Z=1, A=1, q=+1$ has 1 proton, 0 neutrons, 0 electrons). **Anions** carry negative charge ($q < 0$, e.g., $Z=8, A=18, q=-2$ has 8 protons, 10 neutrons, 10 electrons).

## 4. Relative Atomic Mass and Standard Atomic Weights

The **relative atomic mass** (historically and still officially termed **atomic weight**) of a single unbound neutral nuclide $^{i}E$ is the dimensionless ratio of its atomic mass $m_{\mathrm{a}}(^{i}E)$ to the atomic mass constant $m_{\mathrm{u}}$ (`prohaska_ciaaw_2022`, `iupac_goldbook_2025`, term `R05258`):

$$A_{\mathrm{r}}(^{i}E) = \frac{m_{\mathrm{a}}(^{i}E)}{m_{\mathrm{u}}} = \frac{m_{\mathrm{a}}(^{i}E)}{m_{\mathrm{a}}(^{12}\mathrm{C})/12}$$

For an element $E$ in a specific sample $P$ containing isotopes with isotopic amount fractions $x(^{i}E, P)$ satisfying $\sum_i x(^{i}E, P) = 1$, the relative atomic mass is the abundance-weighted mean (`prohaska_ciaaw_2022`):

$$A_{\mathrm{r}}(E, P) = \sum_{i} x(^{i}E, P)\,A_{\mathrm{r}}(^{i}E)$$

Because isotopic abundances vary across terrestrial geological and biological reservoirs, the IUPAC Commission on Isotopic Abundances and Atomic Weights (CIAAW) distinguishes the sample-specific $A_{\mathrm{r}}(E, P)$ from the **standard atomic weight** $A_{\mathrm{r}}^{\circ}(E)$ applicable to normal terrestrial materials (`prohaska_ciaaw_2022`, `ciaaw_table_2024`). For elements exhibiting well-documented natural terrestrial variation (such as H, B, C, N, O, Si, S, Cl, Ar, and Pb), CIAAW expresses $A_{\mathrm{r}}^{\circ}(E)$ as an **interval** $[a, b]$ rather than a single constant (`ciaaw_table_2024`).

**Conceptual Worked Example (Fictional Element Q):** Suppose fictional element Q consists of two isotopes in a specified sample: $^{20}\mathrm{Q}$ with $A_{\mathrm{r}}(^{20}\mathrm{Q}) = 19.992$ (fractional abundance 0.75) and $^{22}\mathrm{Q}$ with $A_{\mathrm{r}}(^{22}\mathrm{Q}) = 21.991$ (fractional abundance 0.25). Then:

$$A_{\mathrm{r}}(\mathrm{Q}) = (0.75)(19.992) + (0.25)(21.991) = 14.994 + 5.49775 = 20.49175$$

Note that $A_{\mathrm{r}}(\mathrm{Q})$ is dimensionless (unit `1`) and non-integer even though each nuclide has an integer mass number.

## 5. Electron Configuration and Introductory Orbital Concepts

In quantum mechanics, electrons do not travel along classical circular tracks; each stationary electronic state is described by a wave function $\psi(\mathbf{r})$ whose squared modulus $|\psi(\mathbf{r})|^2$ represents the spatial probability density—an **atomic orbital** (`schrodinger_1926`, `openstax_chem2e_2019`). Four quantum numbers specify each electron state:

1. **Principal quantum number ($n = 1, 2, 3, \dots$):** Governs shell level and primary radial scale; maximum electrons per shell is $2n^2$.
2. **Azimuthal quantum number ($l = 0, 1, \dots, n-1$):** Governs orbital shape and subshell label: $l = 0$ (s, spherical), $l = 1$ (p, dumbbell), $l = 2$ (d), $l = 3$ (f).
3. **Magnetic quantum number ($m_l = -l, \dots, 0, \dots, +l$):** Governs spatial orientation, giving $2l + 1$ orbitals per subshell.
4. **Spin projection quantum number ($m_s = -\tfrac{1}{2}$ or $+\tfrac{1}{2}$):** Represents intrinsic electron spin.

Three principles guide introductory ground-state **electron configurations**:

- **Pauli Exclusion Principle (`pauli_1925`):** No two electrons in the same atom can share the exact same set of four quantum numbers $(n, l, m_l, m_s)$. Each spatial orbital therefore holds at most 2 electrons with paired opposite spins, yielding subshell capacity $2(2l+1)$ (s: 2, p: 6, d: 10, f: 14).
- **Aufbau Principle and Madelung $(n+l)$ Rule (`openstax_chem2e_2019`):** Ground-state configurations are approximated by populating subshells in order of increasing $n + l$, and for equal $n + l$, increasing $n$: 1s, 2s, 2p, 3s, 3p, 4s, 3d, 4p, and so forth.
- **Hund's Rule of Maximum Multiplicity:** Within degenerate orbitals of the same subshell, electrons occupy separate orbitals singly with parallel spins before pairing, lowering interelectronic Coulomb repulsion and increasing quantum exchange stabilization.

**Critical Caveat on Transition Metals (`schwarz_2010`):** The Madelung $(n+l)$ ordering is an empirical filling mnemonic for neutral main-group elements rather than a universal orbital-energy sequence. Once $Z \ge 21$ (Sc onward), d-orbital collapse drops the compact $(n-1)\mathrm{d}$ subshell below the diffuse $n\mathrm{s}$ subshell in energy. Free neutral atoms such as Cr ($[\mathrm{Ar}]\,3\mathrm{d}^5 4\mathrm{s}^1$) and Cu ($[\mathrm{Ar}]\,3\mathrm{d}^{10} 4\mathrm{s}^1$) deviate from naive Madelung filling due to open-shell Coulomb repulsion and exchange effects, and transition-metal cations lose $n\mathrm{s}$ electrons before $(n-1)\mathrm{d}$ electrons (`schwarz_2010`).

## 6. Limitations of Classical and Semi-Classical Atomic Models

- **Dalton's Solid-Sphere Model (1808):** Accounted for mass conservation and definite proportions, yet treated atoms as indivisible and identical within an element, failing to explain subatomic charge or isotopes.
- **Thomson's Plum-Pudding Model (1904):** Placed electrons inside diffuse positive charge, failing to explain Geiger–Marsden large-angle alpha-particle backscattering (`rutherford_1911`).
- **Rutherford's Nuclear Model (1911):** Correctly inferred a tiny, dense central nucleus (`rutherford_1911`), yet classical electrodynamics predicts that an accelerating orbiting electron would radiate electromagnetic energy continuously and collapse into the nucleus, yielding a continuous spectrum rather than discrete atomic lines (`bohr_1913`).
- **Bohr's Semi-Classical Model (1913):** Postulated quantized circular orbits with angular momentum $L = n\hbar$, accurately reproducing discrete energy levels of isolated one-electron (hydrogenic) atoms (`bohr_1913`):

$$E_n = -\frac{Z^2 R_{\infty} h c}{n^2} \approx -\frac{Z^2 (13.605\,693\,123\,\mathrm{eV})}{n^2}$$

However, the Bohr model fails for all multi-electron atoms (even helium), assigns incorrect ground-state orbital angular momentum ($L = \hbar$ rather than $l = 0$ for 1s), cannot explain directional chemical bonding or spectral line intensities, and contradicts the Heisenberg uncertainty principle by assuming simultaneous exact position and momentum.

## 7. Common Conceptual Misconceptions

1. **Confusing mass number ($A$) with relative atomic mass ($A_{\mathrm{r}}$):** Mass number is always an exact integer count of nucleons for one nuclide; relative atomic mass is a dimensionless, typically non-integer weighted average (and even for a single nuclide other than carbon-12, $A_{\mathrm{r}} \neq A$ due to nucleon mass differences and nuclear binding energy).
2. **Attaching units (`g/mol` or `u`) to $A_{\mathrm{r}}$:** By IUPAC convention, $A_{\mathrm{r}}$ is dimensionless (unit `1`). Atomic mass $m_{\mathrm{a}}$ has units of `u` or `kg`, and molar mass $M$ has units of `kg mol⁻¹` or `g mol⁻¹`.
3. **Treating orbitals as fixed planetary tracks:** An orbital is a three-dimensional probability distribution, not a deterministic circular path.
4. **Assuming 4s is always lower in energy than 3d:** Although 4s fills before 3d in K and Ca, for Sc–Zn the 3d subshell lies lower in energy and 4s electrons are removed first upon ionization (`schwarz_2010`).

## 8. Explicit Assumptions and Scope Limits

This introductory model treats isolated atoms and nuclides in their electronic and nuclear ground states under non-relativistic chemical energies (no nuclear fission, fusion, or radioactive transmutation). Fine-structure spin-orbit coupling, hyperfine nuclear spin splittings, finite nuclear mass corrections, and quantum electrodynamic shifts lie outside this introductory scope.
