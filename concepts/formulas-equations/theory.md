# Chemical Formulas and Symbolic Equations

- **Concept ID:** `chemistry.fundamentals.formulas-equations`
- **Version:** `0.1.0`
- **Validation Level:** `L0` (Preliminary Research Draft)
- **Prerequisites:** `chemistry.fundamentals.atomic-structure`, `chemistry.fundamentals.chemical-bonding`

## 1. Chemical Notation

A **chemical formula** encodes the elemental identity and relative atomic composition of a chemical species using standardized IUPAC conventions (`connelly_redbook_2005`, Chapter IR-4):

- **Element Symbols:** One- or two-letter upright symbols (first letter capitalized, second lowercase), ordered by electronegativity (least electronegative first in binary inorganic compounds, Section IR-4.4.2.1) or alphanumerically (Section IR-4.4.2.2).
- **Right Subscripts:** Positive integers written to the lower right of an element symbol (omitted when equal to 1) specifying how many atoms of that element belong to one formula unit.
- **Enclosing Marks (`(...)`, `[...]`, `{...}`):** Section IR-4.2.3 specifies parentheses around multi-atom groups or ligands multiplied by an external subscript (e.g., $\mathrm{M}(\mathrm{XY}_2)_3$ contains 1 M, 3 X, and 6 Y atoms) and square brackets for repeating chain units or coordination entities.
- **Right Superscripts:** Specify net ionic charge (e.g., 2+, 3−; Section IR-4.3).

## 2. Empirical, Molecular, and Structural Formulas

IUPAC Red Book Section IR-4.2 and the Gold Book (`E02063`, `M03987`) distinguish three levels of compositional representation (`connelly_redbook_2005`, `iupac_goldbook_2025`):

- **Empirical Formula:** Displays the simplest positive whole-number ratio of atoms of each element in a compound (greatest common divisor of all subscripts equals 1). Extended ionic crystals and covalent networks are represented by empirical (formula-unit) formulas.
- **Molecular Formula:** Displays the exact number of atoms of each element in one discrete molecule. Every molecular formula is a positive integer multiple $k$ of its empirical formula:

$$k = \frac{M_{\mathrm{molecular}}}{M_{\mathrm{empirical}}}, \qquad k \in \mathbb{Z}_{>0}$$

- **Structural Formula:** Adds information about interatomic connectivity and spatial arrangement, distinguishing **isomers** that share an identical molecular formula.

**Conceptual Worked Example (Fictional Compound of A and B):** Suppose a fictional molecular substance consists of 50.0% element A (molar mass 40.0 g mol⁻¹) and 50.0% element B (molar mass 20.0 g mol⁻¹) by mass, with molecular molar mass 160.0 g mol⁻¹. On a 100.0 g reference basis: $n_{\mathrm{A}} = 50.0/40.0 = 1.25\text{ mol}$ and $n_{\mathrm{B}} = 50.0/20.0 = 2.50\text{ mol}$. Dividing by 1.25 yields the integer ratio 1 : 2, giving empirical formula $\mathrm{AB}_2$ (empirical molar mass 80.0 g mol⁻¹). Because $k = 160.0 / 80.0 = 2$, the molecular formula is $\mathrm{A}_2\mathrm{B}_4$.

## 3. Conservation of Atoms and Mass

In classical (non-nuclear) chemical reactions, valence electrons redistribute into new bonds while atomic nuclei remain intact. Consequently, **the number of atoms of every chemical element is strictly conserved** between reactants (left side) and products (right side) (`openstax_chem2e_2019`):

$$\sum_{j=1}^{R} c_j\,a_{ij} = \sum_{l=1}^{P} d_l\,b_{il} \qquad \text{for every element } i \in \{1, \dots, E\}$$

where $c_j$ and $d_l$ are positive stoichiometric coefficients and $a_{ij}, b_{il}$ are element subscripts. Multiplying each element's atom balance by its atomic molar mass and summing establishes **conservation of total molar mass**:

$$\sum_{j=1}^{R} c_j M_j = \sum_{l=1}^{P} d_l M_l$$

## 4. Symbolic Chemical Equations: Coefficients vs. Subscripts

A **symbolic chemical equation** maps reactant formulas to product formulas:

$$c_1\,\mathcal{R}_1 + \dots + c_R\,\mathcal{R}_R \longrightarrow d_1\,\mathcal{P}_1 + \dots + d_P\,\mathcal{P}_P$$

- **Subscripts** are fixed structural properties defining *which* chemical substance is present. Altering a subscript changes the substance into an entirely different chemical entity (e.g., $\mathrm{XY}_2$ vs. $\mathrm{XY}_3$).
- **Stoichiometric coefficients** placed *before* each formula scale *how many* formula units participate. Balancing an equation adjusts **only coefficients**, never subscripts.

## 5. Mathematical Balancing via Rational Linear Algebra

Writing atom conservation for all $E$ elements across $S = R + P$ species produces a homogeneous linear system (`thorne_2010`):

$$\mathbf{A}\,\mathbf{x} = \mathbf{0}$$

where entry $A_{ij} = +a_{ij}$ for reactant columns ($1 \le j \le R$) and $A_{i, R+l} = -b_{il}$ for product columns ($1 \le l \le P$), and $\mathbf{x} = [c_1, \dots, c_R, d_1, \dots, d_P]^{\mathsf{T}}$. Computing the **reduced row echelon form (RREF)** over exact rational numbers $\mathbb{Q}$ classifies every symbolic equation systematically (`thorne_2010`):

1. **Unique Stoichiometric Balance ($\dim(\ker \mathbf{A}) = 1$ with all entries of identical sign):** Clearing denominators and dividing by the greatest common divisor produces the unique minimal positive integer coefficients.
   - *Fictional Example 1:* $\mathrm{X}_2 + \mathrm{Y}_2 \to \mathrm{XY}_3$ balances uniquely to $\mathrm{X}_2 + 3\,\mathrm{Y}_2 \to 2\,\mathrm{XY}_3$ (conserving 2 X, 6 Y).
   - *Fictional Example 2:* $\mathrm{A}_2\mathrm{B}_3 + \mathrm{C} \to \mathrm{A} + \mathrm{CB}_2$ balances uniquely to $2\,\mathrm{A}_2\mathrm{B}_3 + 3\,\mathrm{C} \to 4\,\mathrm{A} + 3\,\mathrm{CB}_2$ (conserving 4 A, 6 B, 3 C).
   - *Fictional Example 3:* $\mathrm{P}_3\mathrm{Q}_8 + \mathrm{R}_2 \to \mathrm{PR}_2 + \mathrm{Q}_2\mathrm{R}$ balances uniquely to $\mathrm{P}_3\mathrm{Q}_8 + 5\,\mathrm{R}_2 \to 3\,\mathrm{PR}_2 + 4\,\mathrm{Q}_2\mathrm{R}$ (conserving 3 P, 8 Q, 10 R).
2. **Impossible / Unbalanceable ($\dim(\ker \mathbf{A}) = 0$, or no strictly positive vector exists):** e.g., $\mathrm{X}_2 \to \mathrm{Y}_2$ violates element conservation.
3. **Underdetermined Multi-Reaction System ($\dim(\ker \mathbf{A}) \ge 2$):** Infinitely many independent linear combinations balance the atoms, representing two or more independent chemical reactions combined on one line (`thorne_2010`).

## 6. Common Conceptual Misconceptions, Assumptions, and Limitations

1. **Changing subscripts to force balance:** Invalidates the physical identity of the chemical species.
2. **Assuming the total number of molecules is conserved:** Atoms and total mass are conserved, whereas molecule counts ($\sum c_j$ vs. $\sum d_l$) frequently change (e.g., 1 + 3 = 4 molecules become 2 molecules in $\mathrm{X}_2 + 3\,\mathrm{Y}_2 \to 2\,\mathrm{XY}_3$).
3. **Treating fractional coefficients as mathematically invalid:** Scaling by any positive rational preserves atom conservation; minimal coprime integers are a standardization convention.
4. **Assumptions & Scope Limitations:** Applies strictly to classical non-nuclear chemical regimes where relativistic mass-energy defect ($\Delta E/c^2$) is negligible and formulas have fixed stoichiometric composition (excluding nuclear reactions and non-stoichiometric berthollide solids).
