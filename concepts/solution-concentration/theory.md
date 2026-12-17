# Solution Concentration

- **Concept ID:** `chemistry.quantitative.solution-concentration`
- **Version:** `0.1.0`
- **Validation Level:** `L0` (Preliminary Research Draft)
- **Prerequisites:** `chemistry.quantitative.stoichiometry`, `math.functions.linear-functions`

## 1. Solute, Solvent, and Solution

According to IUPAC (`iupac_goldbook_2025`, term `S05746`), a **solution** is a homogeneous single-phase mixture (in the liquid or solid phase in strict IUPAC usage; introductory texts also treat uniform gaseous mixtures analogously) containing two or more substances whose composition is uniform at the molecular or ionic scale (`openstax_chem2e_2019`). The major continuous-phase component is conventionally designated the **solvent** (index A), and any minor dispersed component is a **solute** (index B). Unlike heterogeneous suspensions or colloidal dispersions, dissolved solute entities do not settle under gravity.

## 2. Four Canonical Concentration Measures

Following the IUPAC Green Book (`brett_greenbook_2023`, `cohen_greenbook_2007`) and Gold Book (`iupac_goldbook_2025`), composition is quantified by four fundamental intensive quantities:

| Quantity | Preferred Symbol | Definition | Coherent SI Unit | Common Unit | Temperature Dependent? |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Amount concentration (molarity) | $c_B$ | $c_B = n_B / V$ | mol m⁻³ | mol L⁻¹ (mol dm⁻³) | Yes (via $V(T)$) |
| Molality | $b_B$ (or $m_B$) | $b_B = n_B / m_A$ | mol kg⁻¹ | mol kg⁻¹ | No |
| Mass fraction | $w_B$ | $w_B = m_B / \sum_i m_i$ | 1 | 1 (or mass %) | No |
| Mole (amount) fraction | $x_B$ | $x_B = n_B / \sum_i n_i$ | 1 | 1 | No |

- **Molar Concentration ($c_B$, Gold Book `A00295`):** Amount of solute B divided by **total volume of the solution** $V$ (note 1 mol L⁻¹ = 1000 mol m⁻³). Because liquid volume expands or contracts with temperature, $c_B$ changes with temperature even when no matter enters or leaves the system.
- **Molality ($b_B$, Gold Book `M03970`):** Amount of solute B divided by **mass of pure solvent** $m_A$—*not* total solution mass. Because mass is invariant with temperature, molality is preferred in colligative thermodynamics (`openstax_chem2e_2019`). Symbol $b_B$ is preferred over $m_B$ to avoid conflict with mass $m$.
- **Mass Fraction ($w_B$, Gold Book `M03722`) and Mole Fraction ($x_B$, Gold Book `A00296`):** Dimensionless ratios bounded on [0, 1] satisfying $\sum_i w_i = 1$ and $\sum_i x_i = 1$.

## 3. Exact Interconversion Relationships (Binary Solution)

For a binary homogeneous solution of solute B (molar mass $M_B$) in solvent A (molar mass $M_A$) with total mass density $\rho = (m_A + m_B)/V$ at fixed temperature and pressure, exact coherent-unit conversions hold without assuming ideal volume additivity (`brett_greenbook_2023`):

$$b_B = \frac{c_B}{\rho - c_B M_B}, \qquad c_B = \frac{\rho\, b_B}{1 + b_B M_B}, \qquad w_B = \frac{c_B M_B}{\rho} = \frac{b_B M_B}{1 + b_B M_B}$$

$$b_B = \frac{w_B}{(1 - w_B) M_B}, \qquad x_B = \frac{b_B M_A}{1 + b_B M_A}, \qquad x_B = \frac{w_B / M_B}{w_B / M_B + (1 - w_B)/M_A}$$

Notice that converting *among* mass-based quantities ($b_B, w_B, x_B$) requires only component molar masses ($M_A, M_B$), whereas converting *to or from* molar concentration $c_B$ strictly requires the solution density $\rho$ at the temperature of interest.

## 4. Hypothetical Mathematical Example (No Real-World Procedures)

Consider an abstract binary mathematical model containing 1.5 mol of hypothetical non-dissociating Solute S (molar mass 60.0 g mol⁻¹) and 25.0 mol of hypothetical Solvent A (molar mass 18.0 g mol⁻¹), with specified solution density 1.08 g mL⁻¹ (1080 kg m⁻³):

1. Component and total masses: $m_{\mathrm{S}} = 1.5 \times 60.0 = 90.0\text{ g}$; $m_{\mathrm{A}} = 25.0 \times 18.0 = 450.0\text{ g} = 0.450\text{ kg}$; total mass 540.0 g.
2. Total solution volume: $V = 540.0 / 1.08 = 500.0\text{ mL} = 0.500\text{ L} = 5.0 \times 10^{-4}\text{ m}^3$.
3. Concentration values:
   - $c_{\mathrm{S}} = 1.5 / 0.500 = 3.00\text{ mol L}^{-1} = 3000\text{ mol m}^{-3}$.
   - $b_{\mathrm{S}} = 1.5 / 0.450 = 10/3 \approx 3.3333\text{ mol kg}^{-1}$.
   - $w_{\mathrm{S}} = 90.0 / 540.0 = 1/6 \approx 0.1667$ ($w_{\mathrm{A}} = 5/6 \approx 0.8333$).
   - $x_{\mathrm{S}} = 1.5 / (25.0 + 1.5) = 3/53 \approx 0.05660$ ($x_{\mathrm{A}} = 50/53 \approx 0.9434$).
4. Cross-check via interconversion formula: $b_{\mathrm{S}} = \dfrac{3.00}{1.08 - (3.00)(0.060)} = \dfrac{3.00}{0.90} = \dfrac{10}{3}\text{ mol kg}^{-1}$ (exact match).

## 5. Model Assumptions, Misconceptions, and Limitations

- **Volume Non-Additivity:** Real solutions generally exhibit nonzero excess volume of mixing ($V \neq V_A^{\circ} + V_B^{\circ}$). Mass is always conserved ($m_{\mathrm{tot}} = m_A + m_B$), whereas volume must be computed from solution density $\rho$.
- **Electrolyte Dissociation and Reactivity:** For dissociating solutes (e.g., $\mathrm{M}_{\nu_+}\mathrm{X}_{\nu_-}$), formal/analytical solute concentration differs from actual ionic species concentrations.
- **Thermodynamic Activity:** In concentrated non-ideal solutions, thermodynamic behavior depends on **activity** ($a_B = \gamma_B b_B / b^\circ$) rather than raw concentration alone.
- **Common Misconception:** Dividing by *total solution mass* instead of *solvent mass* when calculating molality, or assuming 1 mol L⁻¹ equals 1 mol kg⁻¹ regardless of solute volume and density.
