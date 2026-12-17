# Mathematical Derivations — Atomic Structure

## 1. Derivation of Abundance-Weighted Relative Atomic Mass

Consider a macroscopic sample $P$ of chemical element $E$ composed of $k$ distinct isotopes $^{i}E$ ($i = 1, \dots, k$), each present with particle count $N_i$ and individual neutral ground-state atomic mass $m_{\mathrm{a}}(^{i}E)$. The total number of atoms of element $E$ in sample $P$ is $N_{\mathrm{tot}} = \sum_{i=1}^{k} N_i$, and the total mass of element $E$ is $m_{\mathrm{tot}} = \sum_{i=1}^{k} N_i\, m_{\mathrm{a}}(^{i}E)$.

The mean mass per atom in sample $P$ is:

$$\bar{m}_{\mathrm{a}}(E, P) = \frac{m_{\mathrm{tot}}}{N_{\mathrm{tot}}} = \sum_{i=1}^{k} \left(\frac{N_i}{N_{\mathrm{tot}}}\right) m_{\mathrm{a}}(^{i}E)$$

By definition of the isotopic amount fraction (number fraction) $x(^{i}E, P) = N_i / N_{\mathrm{tot}} = n_i / n_{\mathrm{tot}}$, where $\sum_{i=1}^{k} x(^{i}E, P) = 1$, dividing both sides by the atomic mass constant $m_{\mathrm{u}} = m_{\mathrm{a}}(^{12}\mathrm{C})/12$ yields the IUPAC/CIAAW relation (`prohaska_ciaaw_2022`):

$$A_{\mathrm{r}}(E, P) = \frac{\bar{m}_{\mathrm{a}}(E, P)}{m_{\mathrm{u}}} = \sum_{i=1}^{k} x(^{i}E, P)\,\frac{m_{\mathrm{a}}(^{i}E)}{m_{\mathrm{u}}} = \sum_{i=1}^{k} x(^{i}E, P)\,A_{\mathrm{r}}(^{i}E)$$

## 2. Shell and Subshell Electron Capacity from Quantum Number Bounds

For a fixed principal quantum number $n \ge 1$, the allowed azimuthal quantum numbers are $l \in \{0, 1, \dots, n - 1\}$. For each $l$, there are $2l + 1$ magnetic states $m_l \in \{-l, \dots, +l\}$. By the Pauli exclusion principle (`pauli_1925`), each spatial state $(n, l, m_l)$ accepts at most two spin states ($m_s = \pm \tfrac{1}{2}$), giving a subshell capacity of $2(2l+1)$. Summing over all subshells in shell $n$:

$$N_{\max}(n) = \sum_{l=0}^{n-1} 2(2l + 1) = 2 \sum_{l=0}^{n-1} (2l + 1) = 2 n^2$$

using the arithmetic identity $\sum_{l=0}^{n-1}(2l+1) = n^2$. This yields the closed-shell capacities 2, 8, 18, and 32 for $n = 1, 2, 3, 4$.

## 3. Semi-Classical Derivation of Bohr Hydrogenic Energy Levels

Consider a single electron of mass $m_e$ and charge $-e$ moving in a circular orbit of radius $r$ at speed $v$ around an infinitely massive stationary nucleus of charge $+Ze$ (`bohr_1913`). Equating Coulomb attraction to centripetal force gives:

$$\frac{Z e^2}{4\pi \varepsilon_0 r^2} = \frac{m_e v^2}{r} \implies m_e v^2 = \frac{Z e^2}{4\pi \varepsilon_0 r}$$

The total mechanical energy (kinetic plus electrostatic potential energy) is:

$$E = \frac{1}{2} m_e v^2 - \frac{Z e^2}{4\pi \varepsilon_0 r} = -\frac{Z e^2}{8\pi \varepsilon_0 r}$$

Applying Bohr's angular momentum quantization postulate $L = m_e v r = n\hbar$ (with $\hbar = h/(2\pi)$ and $n \in \mathbb{Z}_{>0}$) gives $v = n\hbar / (m_e r)$. Substituting into the force balance yields the quantized orbital radius:

$$r_n = \frac{4\pi \varepsilon_0 \hbar^2}{m_e e^2}\,\frac{n^2}{Z} = \frac{a_0\, n^2}{Z}$$

where $a_0 = 4\pi \varepsilon_0 \hbar^2 / (m_e e^2) = 5.291\,772\,105\,44(82) \times 10^{-11}\,\mathrm{m}$ is the Bohr radius (`mohr_codata_2025`). Substituting $r_n$ back into $E$ yields:

$$E_n = -\frac{Z^2 m_e e^4}{8 \varepsilon_0^2 h^2 n^2} = -\frac{Z^2 R_{\infty} h c}{n^2}$$

where $R_{\infty} = m_e e^4 / (8 \varepsilon_0^2 h^3 c) = 10\,973\,731.568\,157(12)\,\mathrm{m}^{-1}$. Using exact CODATA 2022 constants ($h$, $c$, $e$) gives $R_{\infty} h c / e = 13.605\,693\,122\,990\,514\,\mathrm{eV}$.

**Scope Note:** Full quantum-mechanical derivations of multi-electron atomic wave functions (Hartree–Fock self-consistent field equations and relativistic Dirac theory) require partial differential equations and variational calculus beyond beginner prerequisites and are intentionally omitted rather than heuristically invented.
