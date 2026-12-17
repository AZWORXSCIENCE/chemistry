# Mathematical Derivations — Chemical Formulas and Symbolic Equations

## 1. Showing That Element Conservation Implies Conservation of Molar Mass

Let a balanced symbolic equation contain $R$ reactant species with positive coefficients $c_j$ ($j = 1, \dots, R$) and $P$ product species with positive coefficients $d_l$ ($l = 1, \dots, P$), spanning $E$ chemical elements with atomic molar masses $M^{(i)}$ ($i = 1, \dots, E$). The molar mass of each species is the linear sum of its constituent elemental molar masses (`brett_greenbook_2023`):

$$M_j = \sum_{i=1}^{E} a_{ij} M^{(i)}, \qquad M_l = \sum_{i=1}^{E} b_{il} M^{(i)}$$

Because atom conservation holds for every element $i$, $\sum_{j=1}^{R} c_j a_{ij} = \sum_{l=1}^{P} d_l b_{il}$. Multiplying each equation by $M^{(i)}$ and summing over all $i = 1, \dots, E$:

$$\sum_{j=1}^{R} c_j M_j = \sum_{j=1}^{R} c_j \sum_{i=1}^{E} a_{ij} M^{(i)} = \sum_{i=1}^{E} M^{(i)} \left(\sum_{j=1}^{R} c_j a_{ij}\right) = \sum_{i=1}^{E} M^{(i)} \left(\sum_{l=1}^{P} d_l b_{il}\right) = \sum_{l=1}^{P} d_l M_l$$

Thus, balancing every element's atom count guarantees exact conservation of total molar mass across the reaction arrow.

## 2. Exact Null-Space Derivation for a Fictional Symbolic Equation

Consider balancing the fictional equation $x_1\,\mathrm{A}_2\mathrm{B}_3 + x_2\,\mathrm{C} \to x_3\,\mathrm{A} + x_4\,\mathrm{CB}_2$ (`thorne_2010`). Element conservation for A, B, and C gives three linear homogeneous equations in four unknowns:

$$\begin{aligned}
\mathrm{A}: &\quad 2x_1 - x_3 = 0 \\
\mathrm{B}: &\quad 3x_1 - 2x_4 = 0 \\
\mathrm{C}: &\quad x_2 - x_4 = 0
\end{aligned}
\qquad \Longleftrightarrow \qquad
\mathbf{A}\,\mathbf{x} =
\begin{bmatrix}
2 & 0 & -1 & 0 \\
3 & 0 & 0 & -2 \\
0 & 1 & 0 & -1
\end{bmatrix}
\begin{bmatrix} x_1 \\ x_2 \\ x_3 \\ x_4 \end{bmatrix} = \mathbf{0}$$

Row-reducing $\mathbf{A}$ over $\mathbb{Q}$ to reduced row echelon form yields:

$$\mathrm{RREF}(\mathbf{A}) =
\begin{bmatrix}
1 & 0 & 0 & -\tfrac{2}{3} \\
0 & 1 & 0 & -1 \\
0 & 0 & 1 & -\tfrac{4}{3}
\end{bmatrix}$$

Here $\mathrm{rank}(\mathbf{A}) = 3$, so by the rank-nullity theorem $\dim(\ker \mathbf{A}) = 4 - 3 = 1$, establishing a unique balancing ratio. Setting the free variable $x_4 = t$ gives $\mathbf{x} = t\left[\tfrac{2}{3},\, 1,\, \tfrac{4}{3},\, 1\right]^{\mathsf{T}}$. Clearing denominators via $\mathrm{lcm}(3, 1, 3, 1) = 3$ sets $t = 3$, yielding the minimal coprime positive integer vector $\mathbf{x} = [2, 3, 4, 3]^{\mathsf{T}}$:

$$2\,\mathrm{A}_2\mathrm{B}_3 + 3\,\mathrm{C} \longrightarrow 4\,\mathrm{A} + 3\,\mathrm{CB}_2$$

Verification: A: 2(2) = 4; B: 2(3) = 3(2) = 6; C: 3(1) = 3(1) = 3.
