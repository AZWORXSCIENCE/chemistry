# Mathematical Derivations — Solution Concentration

All derivations below use strictly coherent SI units ($c_B$ in mol m⁻³, $b_B$ in mol kg⁻¹, $\rho$ in kg m⁻³, $M_A, M_B$ in kg mol⁻¹, $w_B, x_B$ dimensionless) for a binary homogeneous solution of solute B in solvent A (`brett_greenbook_2023`). The exact same algebraic equations also hold verbatim when $c_B$ is in mol L⁻¹, $\rho$ is in kg L⁻¹ (numerically equal to g mL⁻¹), and $M_A, M_B$ are in kg mol⁻¹.

## 1. Molar Concentration ($c_B$) ↔ Molality ($b_B$)

Start from mass conservation $m_{\mathrm{tot}} = m_A + m_B$, where $m_{\mathrm{tot}} = \rho V$ and $m_B = n_B M_B$. Therefore the solvent mass is:

$$m_A = \rho V - n_B M_B$$

Substituting $m_A$ into the definition of molality $b_B = n_B / m_A$ and dividing numerator and denominator by solution volume $V > 0$:

$$b_B = \frac{n_B}{\rho V - n_B M_B} = \frac{n_B / V}{\rho - (n_B / V) M_B} = \frac{c_B}{\rho - c_B M_B} \qquad (\rho > c_B M_B)$$

Solving algebraically for $c_B$:

$$b_B (\rho - c_B M_B) = c_B \implies b_B \rho = c_B (1 + b_B M_B) \implies c_B = \frac{\rho\, b_B}{1 + b_B M_B}$$

## 2. Molality ($b_B$) ↔ Mole Fraction ($x_B$)

By definition, $m_A = n_A M_A$, so $b_B = n_B / (n_A M_A)$, which gives the mole ratio $n_B / n_A = b_B M_A$. Substituting into the binary mole fraction definition $x_B = n_B / (n_A + n_B)$:

$$x_B = \frac{n_B / n_A}{1 + n_B / n_A} = \frac{b_B M_A}{1 + b_B M_A}$$

Inverting for $b_B$ (valid for $0 \le x_B < 1$):

$$x_B (1 + b_B M_A) = b_B M_A \implies x_B = b_B M_A (1 - x_B) \implies b_B = \frac{x_B}{(1 - x_B) M_A}$$

## 3. Mass Fraction ($w_B$) ↔ Molality ($b_B$), Molarity ($c_B$), and Mole Fraction ($x_B$)

Since $m_A / m_{\mathrm{tot}} = 1 - w_B$ and $n_B = m_B / M_B = w_B m_{\mathrm{tot}} / M_B$:

$$b_B = \frac{n_B}{m_A} = \frac{w_B m_{\mathrm{tot}} / M_B}{(1 - w_B) m_{\mathrm{tot}}} = \frac{w_B}{(1 - w_B) M_B} \quad \Longleftrightarrow \quad w_B = \frac{b_B M_B}{1 + b_B M_B}$$

Similarly, $w_B = m_B / m_{\mathrm{tot}} = (n_B M_B) / (\rho V) = c_B M_B / \rho$, and:

$$x_B = \frac{m_B / M_B}{m_B / M_B + m_A / M_A} = \frac{w_B / M_B}{w_B / M_B + (1 - w_B) / M_A}$$

Every interconversion is dimensionally exact and holds without assuming zero volume of mixing.
