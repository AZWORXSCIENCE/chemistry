# Mathematical Derivations — Chemical Bonding

## 1. Derivation of the Ideal Tetrahedral Bond Angle

Place a central atom A at the origin $(0, 0, 0)$ of a cube of edge length 2 centered at the origin. Four equivalent ligands positioned at alternating vertices—maximizing all pairwise distances—have position vectors:

$$\mathbf{v}_1 = (1, 1, 1), \quad \mathbf{v}_2 = (1, -1, -1), \quad \mathbf{v}_3 = (-1, 1, -1), \quad \mathbf{v}_4 = (-1, -1, 1)$$

Each vector has Euclidean norm $\|\mathbf{v}_i\| = \sqrt{1^2 + 1^2 + 1^2} = \sqrt{3}$. For any distinct pair $i \neq j$, the dot product is $\mathbf{v}_i \cdot \mathbf{v}_j = 1 - 1 - 1 = -1$. Applying the dot-product definition $\mathbf{v}_i \cdot \mathbf{v}_j = \|\mathbf{v}_i\|\,\|\mathbf{v}_j\|\cos\theta$ yields the exact tetrahedral angle:

$$\cos\theta = \frac{-1}{\sqrt{3}\cdot\sqrt{3}} = -\frac{1}{3} \implies \theta = \arccos\!\left(-\frac{1}{3}\right) \approx 1.910\,633\,236\,\mathrm{rad} \approx 109.471\,220\,634^\circ$$

## 2. Exact Conversion Between SI Dipole Units and Debye

Historically, the debye (D) was defined in Gaussian electrostatic units as $1\,\mathrm{D} = 10^{-18}\,\mathrm{statC\cdot cm}$. Because $1\,\mathrm{C} = 10\,(c / \mathrm{m\,s}^{-1})\,\mathrm{statC}$ with the exact SI speed of light $c = 299\,792\,458\text{ m s}^{-1}$ (`mohr_codata_2025`), one statcoulomb equals $1\,\mathrm{statC} = \dfrac{10^{-1}}{299\,792\,458}\,\mathrm{C}$. Combining with $1\,\mathrm{cm} = 10^{-2}\,\mathrm{m}$ yields:

$$1\,\mathrm{D} = 10^{-18} \times \left(\frac{10^{-1}}{299\,792\,458}\,\mathrm{C}\right) \times \left(10^{-2}\,\mathrm{m}\right) = \frac{10^{-21}}{299\,792\,458}\,\mathrm{C\,m} \approx 3.335\,640\,951\,981\,5205 \times 10^{-30}\,\mathrm{C\,m}$$

For a hypothetical bond with partial charge $q = 0.20\,e$ and bond length $r = 125.0\text{ pm} = 1.250 \times 10^{-10}\text{ m}$:

$$\mu = (0.20)(1.602\,176\,634 \times 10^{-19}\,\mathrm{C})(1.250 \times 10^{-10}\,\mathrm{m}) = 4.005\,441\,585 \times 10^{-30}\,\mathrm{C\,m} \approx 1.200\,801\,\mathrm{D}$$

## 3. Formal Charge Conservation Identity

Let a molecular entity with net charge $q_{\mathrm{net}}$ consist of $M$ atoms having neutral valence counts $V_k$, nonbonding electrons $N_{\mathrm{nb}, k}$, and bonding electrons $N_{\mathrm{b}, k}$ incident on atom $k$. The total number of valence electrons in the structure is $N_{\mathrm{tot}} = \sum_{k=1}^{M} V_k - q_{\mathrm{net}}$. Since every shared bonding pair is counted once at each of its two endpoints, $\sum_{k=1}^{M} \tfrac{1}{2} N_{\mathrm{b}, k}$ equals the total number of bonding electrons, so $N_{\mathrm{tot}} = \sum_{k=1}^{M} (N_{\mathrm{nb}, k} + \tfrac{1}{2} N_{\mathrm{b}, k})$. Summing $q_{f,k} = V_k - N_{\mathrm{nb}, k} - \tfrac{1}{2} N_{\mathrm{b}, k}$ across all atoms gives:

$$\sum_{k=1}^{M} q_{f,k} = \sum_{k=1}^{M} V_k - N_{\mathrm{tot}} = q_{\mathrm{net}}$$

**Scope Note:** Pauling's fractional ionic character $f_{\mathrm{ionic}} = 1 - \exp(-0.25(\Delta\chi)^2)$ is an empirical correlation fitted to diatomic dipole data, not a first-principles quantum derivation (`pauling_1932`, `zhao_frenking_2019`).
