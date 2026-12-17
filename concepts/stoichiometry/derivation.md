# Mathematical Derivations — Stoichiometry and Mole Ratios

## 1. Derivation of Exact Mass Conservation Across Arbitrary Reaction Extent $\xi$

Consider a closed reaction system with $S$ chemical species obeying the balanced equation $\sum_{i=1}^{S} \nu_i \mathcal{X}_i = 0$ (where $\nu_i < 0$ for reactants and $\nu_i > 0$ for products). By `chemistry.fundamentals.formulas-equations`, element conservation implies $\sum_{i=1}^{S} \nu_i M_i = 0$.

At any extent of reaction $\xi \in [0, \xi_{\max}]$, the amount of substance of species $i$ is $n_i(\xi) = n_{i,0} + \nu_i \xi$, and its mass is $m_i(\xi) = n_i(\xi) M_i$. Summing over all $S$ species yields the total system mass $m_{\mathrm{tot}}(\xi)$:

$$m_{\mathrm{tot}}(\xi) = \sum_{i=1}^{S} n_i(\xi) M_i = \sum_{i=1}^{S} (n_{i,0} + \nu_i \xi) M_i = \underbrace{\sum_{i=1}^{S} n_{i,0} M_i}_{m_{\mathrm{tot}}(0)} + \xi \underbrace{\sum_{i=1}^{S} \nu_i M_i}_{=\,0} = m_{\mathrm{tot}}(0)$$

Hence $\Delta m_{\mathrm{tot}}(\xi) = m_{\mathrm{tot}}(\xi) - m_{\mathrm{tot}}(0) \equiv 0$ identically for all valid extents $\xi$ (`marquardt_mole_2018`).

## 2. Derivation of Limiting-Reactant Upper Bound $\xi_{\max}$

Physical non-negativity requires $n_i(\xi) = n_{i,0} + \nu_i \xi \ge 0$ for every species $i$. For products ($\nu_i > 0$) with $n_{i,0} \ge 0$, this inequality holds automatically for all $\xi \ge 0$. For each reactant ($\nu_i = -|\nu_i| < 0$):

$$n_{i,0} - |\nu_i|\,\xi \ge 0 \quad \Longleftrightarrow \quad \xi \le \frac{n_{i,0}}{|\nu_i|}$$

Satisfying all reactant constraints simultaneously restricts $\xi$ to the intersection $\xi \le \min_{i \in \mathrm{reactants}} (n_{i,0} / |\nu_i|) = \xi_{\max}$.

## 3. Linking Molar Mass Constant $M_{\mathrm{u}}$ to Atomic Mass Constant $m_{\mathrm{u}}$

Because $m_B = N_B m_{\mathrm{a}}(B)$ and $n_B = N_B / N_{\mathrm{A}}$, the molar mass of entity $B$ is:

$$M_B = \frac{m_B}{n_B} = \frac{N_B\, m_{\mathrm{a}}(B)}{N_B / N_{\mathrm{A}}} = N_{\mathrm{A}}\, m_{\mathrm{a}}(B) = N_{\mathrm{A}}\, (A_{\mathrm{r}}(B)\, m_{\mathrm{u}}) = A_{\mathrm{r}}(B)\, (N_{\mathrm{A}} m_{\mathrm{u}}) = A_{\mathrm{r}}(B)\, M_{\mathrm{u}}$$

With CODATA 2022 values (`mohr_codata_2025`, `bipm_mole_mep_2025`):

$$M_{\mathrm{u}} = (6.022\,140\,76 \times 10^{23}\,\mathrm{mol}^{-1})(1.660\,539\,068\,92 \times 10^{-27}\,\mathrm{kg}) \approx 1.000\,000\,001\,05 \times 10^{-3}\,\mathrm{kg\,mol}^{-1}$$
