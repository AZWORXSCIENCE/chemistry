# Stoichiometry and Mole Ratios

- **Concept ID:** `chemistry.quantitative.stoichiometry`
- **Version:** `0.1.0`
- **Validation Level:** `L0` (Preliminary Research Draft)
- **Prerequisites:** `chemistry.fundamentals.formulas-equations`, `physics.measurement.si-units`, `math.algebra.linear-equations`

## 1. Amount of Substance, the Mole, and the Avogadro Constant

**Amount of substance** (symbol $n$, SI base unit **mole**, symbol `mol`) is the SI base quantity that measures the ensemble size of specified **elementary entities** (`bipm_si_brochure_2019`, `iupac_goldbook_2025`, term `A00297`). Following the 26th CGPM revision effective 20 May 2019 (`bipm_si_brochure_2019`, `bipm_mole_mep_2025`, `marquardt_mole_2018`), one mole contains **exactly** 6.022 140 76 × 10²³ elementary entities. This fixed numerical value is the Avogadro number; when expressed in mol⁻¹, it defines the exact **Avogadro constant**:

$$N_{\mathrm{A}} = 6.022\,140\,76 \times 10^{23}\,\mathrm{mol}^{-1} \quad (\text{exact, zero uncertainty})$$

Whenever amount of substance is stated, the elementary entity—an atom, molecule, ion, electron, or specified formula unit—must be explicitly identified (e.g., 1 mol of X atoms vs. 1 mol of X₂ molecules). Amount of substance $n$ and entity count $N$ are strictly proportional:

$$n = \frac{N}{N_{\mathrm{A}}} \quad \Longleftrightarrow \quad N = n\,N_{\mathrm{A}}$$

## 2. Molar Mass and the Post-2019 Molar Mass Constant

The **molar mass** $M_B$ of a specified entity $B$ is the mass per amount of substance (`brett_greenbook_2023`, `bipm_mole_mep_2025`):

$$M_B = \frac{m_B}{n_B} = A_{\mathrm{r}}(B)\,M_{\mathrm{u}}$$

Its coherent SI unit is kg mol⁻¹, while g mol⁻¹ (10⁻³ kg mol⁻¹) is standard in chemistry. A subtle metrological consequence of the 2019 SI redefinition (`marquardt_mole_2018`, `bipm_mole_mep_2025`, `mohr_codata_2025`) is that because $N_{\mathrm{A}}$ is now fixed while $1\,\mathrm{u} = m_{\mathrm{u}} = m_{\mathrm{a}}(^{12}\mathrm{C})/12$ remains tied to carbon-12, the **molar mass constant** $M_{\mathrm{u}} = N_{\mathrm{A}} m_{\mathrm{u}}$ is no longer exact:

$$M_{\mathrm{u}} = 1.000\,000\,001\,05(31) \times 10^{-3}\,\mathrm{kg\,mol}^{-1}, \qquad M(^{12}\mathrm{C}) = 12.000\,000\,0126(37) \times 10^{-3}\,\mathrm{kg\,mol}^{-1}$$

The relative discrepancy from 1 g mol⁻¹ is approximately 1.05 × 10⁻⁹—negligible for introductory chemistry yet essential for precision metrology.

## 3. Particle–Mole–Mass Interconversions and Quantity Calculus

Combining $n = N / N_{\mathrm{A}}$ and $n = m / M$ links microscopic particle counts to macroscopic masses via amount of substance:

$$\frac{N}{N_{\mathrm{A}}} = n = \frac{m}{M}$$

Using **quantity calculus** (`brett_greenbook_2023`)—where every physical quantity is $Q = \{Q\}[Q]$ and units obey ordinary algebra—prevents dimensional conversion errors.

**Fictional Worked Example 1:** Consider fictional substance Z with molar mass 50.0 g mol⁻¹ and sample mass 125.0 g:

$$n_{\mathrm{Z}} = \frac{125.0\,\mathrm{g}}{50.0\,\mathrm{g\,mol}^{-1}} = 2.50\,\mathrm{mol}, \qquad N_{\mathrm{Z}} = (2.50\,\mathrm{mol})(6.022\,140\,76 \times 10^{23}\,\mathrm{mol}^{-1}) = 1.505\,535\,19 \times 10^{24}\,\text{entities}$$

## 4. Symbolic Mole Ratios, Extent of Reaction, and Abstract Conservation Models

**Stoichiometry** (`iupac_goldbook_2025`, term `S06026`) quantifies fixed molar proportions in balanced chemical equations. Assigning **signed stoichiometric numbers** $\nu_i$ ($\nu_i < 0$ for reactants, $\nu_i > 0$ for products), the molar amount of every participating species evolves linearly with a single progress variable—the **extent of reaction** $\xi$ (unit `mol`, `iupac_goldbook_2025`, term `E02283`):

$$n_i = n_{i,0} + \nu_i\,\xi \qquad \Longrightarrow \qquad \frac{\Delta n_i}{\nu_i} = \frac{\Delta n_j}{\nu_j} = \xi$$

Because no reactant amount can become negative ($n_i \ge 0$), complete conversion halts at the **maximum extent of reaction**:

$$\xi_{\max} = \min_{i \in \mathrm{reactants}} \left(\frac{n_{i,0}}{|\nu_i|}\right)$$

Any reactant attaining this minimum is a **limiting species** (all reactants tie simultaneously if initial amounts match the exact stoichiometric ratio).

**Abstract Conservation-Based Model (Fictional Reaction):** Consider $2\,\mathrm{A} + 3\,\mathrm{B} \longrightarrow \mathrm{C} + 2\,\mathrm{D}$ ($\nu_{\mathrm{A}} = -2, \nu_{\mathrm{B}} = -3, \nu_{\mathrm{C}} = +1, \nu_{\mathrm{D}} = +2$) with mass-conserving fictional molar masses $M_{\mathrm{A}} = 20.0$, $M_{\mathrm{B}} = 30.0$, $M_{\mathrm{C}} = 50.0$, and $M_{\mathrm{D}} = 40.0\text{ g mol}^{-1}$ (reactant sum 2(20) + 3(30) = 130 g mol⁻¹ = product sum 1(50) + 2(40)). Starting from 5.0 mol A, 6.0 mol B, and 0 mol C and D:

1. $\xi_{\max} = \min(5.0/2,\, 6.0/3) = \min(2.5,\, 2.0) = 2.0\text{ mol}$, so B is the limiting species.
2. Final amounts: 1.0 mol A, 0.0 mol B, 2.0 mol C, and 4.0 mol D.
3. Total mass conservation check: initial mass 5(20) + 6(30) = 280.0 g; final mass 1(20) + 0(30) + 2(50) + 4(40) = 280.0 g (exact residual 0.0 g).

## 5. Mathematical Assumptions, Misconceptions, and Limitations

- **Idealized Complete Single-Step Model:** Textbook stoichiometry assumes a closed system, pure substances, zero side reactions, and irreversible complete consumption ($\xi = \xi_{\max}$). Real chemical systems frequently halt at thermodynamic equilibrium ($\xi_{\mathrm{eq}} < \xi_{\max}$) or kinetic limits.
- **Misconception:** Applying stoichiometric coefficients directly to *grams* instead of *moles*. Coefficients represent ratios of elementary entities (and thus moles), never direct mass ratios unless molar masses happen to be identical.
- **Misconception:** Choosing the limiting reactant as whichever species has the smallest initial mass or smallest initial mole count without dividing by $|\nu_i|$.
