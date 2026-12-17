# Mathematical Derivations and Symbolic Analysis — Periodic Table and Trends

## 1. Linear Slope of Slater's $Z_{\mathrm{eff}}$ Across a Main-Group Period

Let a Period 2 neutral atom ($3 \le Z \le 10$) have core configuration 1s² and $m = Z - 2$ valence electrons in the (2s, 2p) Slater group (`slater_1930`). For one selected valence electron, there are $m - 1 = Z - 3$ other same-group electrons (each contributing 0.35 to $\sigma$) and 2 core 1s electrons in shell $n - 1 = 1$ (each contributing 0.85 to $\sigma$). Hence:

$$\sigma(Z) = 2(0.85) + 0.35(Z - 3) = 1.70 + 0.35 Z - 1.05 = 0.65 + 0.35 Z$$

Substituting into $Z_{\mathrm{eff}} = Z - \sigma(Z)$ yields:

$$Z_{\mathrm{eff}}(Z) = Z - (0.65 + 0.35 Z) = 0.65 Z - 0.65 = 0.65(Z - 1)$$

Thus, Slater's rule predicts a constant step $\Delta Z_{\mathrm{eff}} = +0.65$ per unit increase in $Z$ across Period 2 (from $Z_{\mathrm{eff}}(\mathrm{Li}) = 1.30$ to $Z_{\mathrm{eff}}(\mathrm{Ne}) = 5.85$). For an **isoelectronic series** with fixed $N_e = 10$ (1s² 2s² 2p⁶, e.g., O²⁻, F⁻, Ne, Na⁺, Mg²⁺), $\sigma$ is held fixed at $2(0.85) + 7(0.35) = 4.15$, so:

$$Z_{\mathrm{eff}}(Z; N_e=10) = Z - 4.15 \implies \Delta Z_{\mathrm{eff}} = +1.00 \text{ per proton}$$

This steeper +1.00 slope explains why ionic radii contract strongly across an isoelectronic series.

## 2. Scaling of Atomic Size and Ionization Energy via Effective Hydrogenic Model

Substituting $Z \to Z_{\mathrm{eff}}$ and $n \to n^*$ (effective principal quantum number) into the hydrogenic radius and energy expressions from `chemistry.fundamentals.atomic-structure` gives qualitative scaling laws:

$$\langle r \rangle \propto \frac{(n^*)^2}{Z_{\mathrm{eff}}}, \qquad I_1 \propto \frac{Z_{\mathrm{eff}}^2}{(n^*)^2}$$

Across a period ($n^*$ roughly constant, $Z_{\mathrm{eff}}$ increasing), $\langle r \rangle$ decreases and $I_1$ increases. Down a group (increase in $n^*$ dominates over slower growth in $Z_{\mathrm{eff}}$), $\langle r \rangle$ increases and $I_1$ decreases.

## 3. Allen Spectroscopic Electronegativity as Valence-Weighted Mean Energy

For a main-group atom with $n_s$ valence s electrons (multiplet-averaged one-electron ionization energy $\varepsilon_s$) and $n_p$ valence p electrons ($\varepsilon_p$), the total valence binding energy normalized per valence electron (configuration energy, $CE$) is (`allen_1989`):

$$CE = \frac{n_s \varepsilon_s + n_p \varepsilon_p}{n_s + n_p}, \qquad \chi_{\mathrm{spec}} = k\,CE$$

For a hypothetical atom with $n_s = 2$, $\varepsilon_s = 20.0\text{ eV}$, $n_p = 4$, $\varepsilon_p = 12.0\text{ eV}$, and $k = 0.169\text{ eV}^{-1}$:

$$CE = \frac{2(20.0) + 4(12.0)}{2 + 4} = \frac{88}{6} = \frac{44}{3}\,\mathrm{eV} \approx 14.666\,667\,\mathrm{eV}, \qquad \chi_{\mathrm{spec}} = 0.169 \times \frac{44}{3} \approx 2.478\,667$$

**Why No Closed-Form First-Principles Derivation Exists for General Periodic Trends:** Exact atomic radii, ionization energies, and electron affinities of multi-electron atoms arise from correlated many-body Schrödinger/Dirac Hamiltonians with non-separable $\sum_{i<j} e^2/(4\pi\varepsilon_0 r_{ij})$ terms; they cannot be derived analytically in closed form and must be obtained from spectroscopic measurement or numerical quantum-chemical methods (`clementi_raimondi_1963`, `kramida_nist_asd_2024`).
