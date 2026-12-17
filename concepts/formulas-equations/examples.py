"""Deterministic computational examples for chemistry.fundamentals.formulas-equations.

Uses Python standard library only (math, fractions). Implements empirical/molecular
formula resolution and exact rational Gauss-Jordan null-space balancing for benign
fictional symbolic equations.
"""

from __future__ import annotations

import math
from fractions import Fraction
from typing import Dict, List, Optional, Sequence


def _require_int(value: object, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer, got {type(value).__name__}.")
    return value


def _require_finite_float(value: object, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    fval = float(value)
    if not math.isfinite(fval):
        raise ValueError(f"{name} must be finite, got {value}.")
    return fval


def empirical_and_molecular_formula(
    mass_fractions: Dict[str, float],
    molar_masses_g_per_mol: Dict[str, float],
    molecular_molar_mass_g_per_mol: Optional[float] = None,
    max_multiplier: int = 12,
    sum_tol: float = 1e-4,
    int_tol: float = 1e-2,
) -> Dict[str, object]:
    """Derive empirical subscripts (and molecular subscripts if molar mass is supplied)."""
    if not isinstance(mass_fractions, dict) or not isinstance(molar_masses_g_per_mol, dict):
        raise TypeError("mass_fractions and molar_masses_g_per_mol must be dicts.")
    if not mass_fractions:
        raise ValueError("mass_fractions must be non-empty.")
    if set(mass_fractions.keys()) != set(molar_masses_g_per_mol.keys()):
        raise ValueError("Element keys in mass_fractions and molar_masses_g_per_mol must match.")
    max_m = _require_int(max_multiplier, "max_multiplier")
    if not (1 <= max_m <= 50):
        raise ValueError("max_multiplier must be in [1, 50].")
    total_w = 0.0
    moles_per_100g: Dict[str, float] = {}
    for el, w_raw in mass_fractions.items():
        if not isinstance(el, str) or not el.strip():
            raise ValueError("Element symbols must be non-empty strings.")
        w = _require_finite_float(w_raw, f"mass_fractions[{el}]")
        mm = _require_finite_float(molar_masses_g_per_mol[el], f"molar_masses_g_per_mol[{el}]")
        if not (0.0 < w <= 1.0):
            raise ValueError(f"mass_fractions[{el}] must be in (0, 1], got {w}.")
        if not (0.5 <= mm <= 500.0):
            raise ValueError(f"molar_masses_g_per_mol[{el}] must be in [0.5, 500.0], got {mm}.")
        total_w += w
        moles_per_100g[el] = (100.0 * w) / mm
    if abs(total_w - 1.0) > sum_tol:
        raise ValueError(f"mass_fractions must sum to 1.0 within {sum_tol}, got {total_w:.8f}.")
    min_mol = min(moles_per_100g.values())
    rel_ratios = {el: val / min_mol for el, val in moles_per_100g.items()}
    emp_subscripts: Optional[Dict[str, int]] = None
    for mult in range(1, max_m + 1):
        candidate = {el: round(r * mult) for el, r in rel_ratios.items()}
        if all(
            c >= 1 and abs(rel_ratios[el] * mult - c) <= int_tol * mult
            for el, c in candidate.items()
        ):
            g = 0
            for c in candidate.values():
                g = math.gcd(g, c)
            emp_subscripts = {el: c // g for el, c in candidate.items()}
            break
    if emp_subscripts is None:
        raise ValueError("Could not resolve integer empirical subscripts within tolerances.")
    emp_molar_mass = sum(
        emp_subscripts[el] * float(molar_masses_g_per_mol[el]) for el in emp_subscripts
    )
    result: Dict[str, object] = {
        "empirical_subscripts": emp_subscripts,
        "empirical_molar_mass_g_per_mol": emp_molar_mass,
    }
    if molecular_molar_mass_g_per_mol is not None:
        m_mol = _require_finite_float(
            molecular_molar_mass_g_per_mol, "molecular_molar_mass_g_per_mol"
        )
        if not (0.5 <= m_mol <= 1e5):
            raise ValueError("molecular_molar_mass_g_per_mol must be in [0.5, 1e5].")
        k_float = m_mol / emp_molar_mass
        k_int = round(k_float)
        if k_int < 1 or abs(k_float - k_int) > int_tol * max(1, k_int):
            raise ValueError(
                f"molecular_molar_mass_g_per_mol ({m_mol}) is not an integer multiple of "
                f"empirical molar mass ({emp_molar_mass})."
            )
        result["multiplier_k"] = k_int
        result["molecular_subscripts"] = {el: c * k_int for el, c in emp_subscripts.items()}
    return result


def balance_symbolic_equation(
    reactants: Sequence[Dict[str, int]],
    products: Sequence[Dict[str, int]],
) -> Dict[str, object]:
    """Balance a symbolic equation via exact rational Gauss-Jordan null-space elimination."""
    if not isinstance(reactants, (list, tuple)) or not isinstance(products, (list, tuple)):
        raise TypeError("reactants and products must be sequences of element-count dicts.")
    if len(reactants) == 0 or len(products) == 0:
        raise ValueError("Both reactants and products must be non-empty.")
    if len(reactants) + len(products) > 20:
        raise ValueError("Total number of species must not exceed 20.")
    species_all = list(reactants) + list(products)
    elements: List[str] = []
    for idx, sp in enumerate(species_all):
        if not isinstance(sp, dict) or not sp:
            raise ValueError(f"Species at index {idx} must be a non-empty dict.")
        for el, cnt in sp.items():
            if not isinstance(el, str) or not el.strip():
                raise ValueError("Element keys must be non-empty strings.")
            c_int = _require_int(cnt, f"species[{idx}][{el}]")
            if not (1 <= c_int <= 100):
                raise ValueError(f"Subscript for {el} must be in [1, 100], got {c_int}.")
            if el not in elements:
                elements.append(el)
    elements.sort()
    n_rows, n_cols, n_react = len(elements), len(species_all), len(reactants)
    mat: List[List[Fraction]] = [
        [
            Fraction(sp.get(el, 0)) if j < n_react else Fraction(-sp.get(el, 0))
            for j, sp in enumerate(species_all)
        ]
        for el in elements
    ]
    pivot_cols: List[int] = []
    r = 0
    for c in range(n_cols):
        if r >= n_rows:
            break
        pivot_row = next((i for i in range(r, n_rows) if mat[i][c] != 0), None)
        if pivot_row is None:
            continue
        mat[r], mat[pivot_row] = mat[pivot_row], mat[r]
        pv = mat[r][c]
        mat[r] = [v / pv for v in mat[r]]
        for i in range(n_rows):
            if i != r and mat[i][c] != 0:
                factor = mat[i][c]
                mat[i] = [mat[i][k] - factor * mat[r][k] for k in range(n_cols)]
        pivot_cols.append(c)
        r += 1
    free_cols = [c for c in range(n_cols) if c not in pivot_cols]
    if len(free_cols) == 0:
        raise ValueError("No non-trivial stoichiometric balance exists (nullity = 0).")
    if len(free_cols) > 1:
        raise ValueError(f"Equation is stoichiometrically underdetermined (nullity = {len(free_cols)} > 1).")
    free_c = free_cols[0]
    vec = [Fraction(0)] * n_cols
    vec[free_c] = Fraction(1)
    for row_idx, p_col in enumerate(pivot_cols):
        vec[p_col] = -mat[row_idx][free_c]
    lcm_den = 1
    for f in vec:
        lcm_den = math.lcm(lcm_den, f.denominator)
    ints = [int(f * lcm_den) for f in vec]
    if all(v < 0 for v in ints):
        ints = [-v for v in ints]
    if any(v <= 0 for v in ints):
        raise ValueError(f"No strictly positive stoichiometric solution exists (got {ints}).")
    g = 0
    for v in ints:
        g = math.gcd(g, v)
    coeffs = [v // g for v in ints]
    r_coeffs, p_coeffs = coeffs[:n_react], coeffs[n_react:]
    atom_balance: Dict[str, int] = {}
    for el in elements:
        lhs = sum(c * sp.get(el, 0) for c, sp in zip(r_coeffs, reactants))
        rhs = sum(c * sp.get(el, 0) for c, sp in zip(p_coeffs, products))
        if lhs != rhs:
            raise RuntimeError(f"Conservation check failed for {el}: {lhs} != {rhs}.")
        atom_balance[el] = lhs
    return {
        "reactant_coefficients": r_coeffs,
        "product_coefficients": p_coeffs,
        "conserved_atom_counts": atom_balance,
    }


if __name__ == "__main__":
    print(
        "Fictional formula A,B:",
        empirical_and_molecular_formula({"A": 0.50, "B": 0.50}, {"A": 40.0, "B": 20.0}, 160.0),
    )
    print(
        "Balance A2B3 + C -> A + CB2:",
        balance_symbolic_equation([{"A": 2, "B": 3}, {"C": 1}], [{"A": 1}, {"C": 1, "B": 2}]),
    )
