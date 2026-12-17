"""Deterministic computational examples for chemistry.quantitative.solution-concentration.

Uses Python standard library only. Strictly hypothetical mathematical binary-solution
models; contains no real-world laboratory preparation procedures.
"""

from __future__ import annotations

import math
from typing import Dict


def _require_finite_float(value: object, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    fval = float(value)
    if not math.isfinite(fval):
        raise ValueError(f"{name} must be finite, got {value}.")
    return fval


def compute_concentrations_binary(
    solute_moles_mol: float,
    solvent_moles_mol: float,
    solute_molar_mass_g_per_mol: float,
    solvent_molar_mass_g_per_mol: float,
    solution_density_g_per_ml: float,
) -> Dict[str, float]:
    """Compute c_B (mol/L, mol/m^3), b_B (mol/kg), w_B, and x_B for a binary solution."""
    n_b = _require_finite_float(solute_moles_mol, "solute_moles_mol")
    n_a = _require_finite_float(solvent_moles_mol, "solvent_moles_mol")
    m_b_molar = _require_finite_float(solute_molar_mass_g_per_mol, "solute_molar_mass_g_per_mol")
    m_a_molar = _require_finite_float(solvent_molar_mass_g_per_mol, "solvent_molar_mass_g_per_mol")
    rho = _require_finite_float(solution_density_g_per_ml, "solution_density_g_per_ml")
    if not (0.0 <= n_b <= 1e6):
        raise ValueError(f"solute_moles_mol must be in [0, 1e6], got {n_b}.")
    if not (0.0 < n_a <= 1e6):
        raise ValueError(f"solvent_moles_mol must be in (0, 1e6], got {n_a}.")
    if not (1.0 <= m_b_molar <= 1e5) or not (1.0 <= m_a_molar <= 1e5):
        raise ValueError("Molar masses must be in [1.0, 1e5] g/mol.")
    if not (0.1 <= rho <= 25.0):
        raise ValueError(f"solution_density_g_per_ml must be in [0.1, 25.0] g/mL, got {rho}.")
    mass_b_g = n_b * m_b_molar
    mass_a_g = n_a * m_a_molar
    mass_a_kg = mass_a_g / 1000.0
    total_mass_g = mass_a_g + mass_b_g
    volume_l = (total_mass_g / rho) / 1000.0
    c_mol_l = n_b / volume_l
    b_mol_kg = n_b / mass_a_kg
    w_b = mass_b_g / total_mass_g
    x_b = n_b / (n_a + n_b)
    return {
        "total_mass_g": total_mass_g,
        "solution_volume_l": volume_l,
        "molar_concentration_mol_per_l": c_mol_l,
        "molar_concentration_mol_per_m3": c_mol_l * 1000.0,
        "molality_mol_per_kg": b_mol_kg,
        "mass_fraction_solute": w_b,
        "mass_fraction_solvent": 1.0 - w_b,
        "mole_fraction_solute": x_b,
        "mole_fraction_solvent": 1.0 - x_b,
    }


def molarity_to_molality(
    c_mol_per_l: float,
    density_g_per_ml: float,
    solute_molar_mass_g_per_mol: float,
) -> float:
    """Convert c_B (mol/L) to molality b_B (mol/kg solvent) using solution density."""
    c = _require_finite_float(c_mol_per_l, "c_mol_per_l")
    rho = _require_finite_float(density_g_per_ml, "density_g_per_ml")
    mm_b = _require_finite_float(solute_molar_mass_g_per_mol, "solute_molar_mass_g_per_mol")
    if not (0.0 <= c <= 1e4):
        raise ValueError("c_mol_per_l must be in [0, 1e4].")
    if not (0.1 <= rho <= 25.0):
        raise ValueError("density_g_per_ml must be in [0.1, 25.0].")
    if not (1.0 <= mm_b <= 1e5):
        raise ValueError("solute_molar_mass_g_per_mol must be in [1.0, 1e5].")
    solvent_mass_kg_per_l = rho - c * (mm_b / 1000.0)
    if solvent_mass_kg_per_l <= 0.0:
        raise ValueError("Physical impossibility: rho <= c * M_B (non-positive solvent mass).")
    return c / solvent_mass_kg_per_l


def molality_to_molarity(
    b_mol_per_kg: float,
    density_g_per_ml: float,
    solute_molar_mass_g_per_mol: float,
) -> float:
    """Convert molality b_B (mol/kg solvent) to c_B (mol/L) using solution density."""
    b = _require_finite_float(b_mol_per_kg, "b_mol_per_kg")
    rho = _require_finite_float(density_g_per_ml, "density_g_per_ml")
    mm_b = _require_finite_float(solute_molar_mass_g_per_mol, "solute_molar_mass_g_per_mol")
    if not (0.0 <= b <= 1e5):
        raise ValueError("b_mol_per_kg must be in [0, 1e5].")
    if not (0.1 <= rho <= 25.0):
        raise ValueError("density_g_per_ml must be in [0.1, 25.0].")
    if not (1.0 <= mm_b <= 1e5):
        raise ValueError("solute_molar_mass_g_per_mol must be in [1.0, 1e5].")
    return (rho * b) / (1.0 + b * (mm_b / 1000.0))


def molality_to_mole_fraction(
    b_mol_per_kg: float,
    solvent_molar_mass_g_per_mol: float,
) -> float:
    """Convert molality b_B (mol/kg) to binary solute mole fraction x_B (dimensionless)."""
    b = _require_finite_float(b_mol_per_kg, "b_mol_per_kg")
    mm_a = _require_finite_float(solvent_molar_mass_g_per_mol, "solvent_molar_mass_g_per_mol")
    if not (0.0 <= b <= 1e5):
        raise ValueError("b_mol_per_kg must be in [0, 1e5].")
    if not (1.0 <= mm_a <= 1e5):
        raise ValueError("solvent_molar_mass_g_per_mol must be in [1.0, 1e5].")
    m_a_kg = mm_a / 1000.0
    return (b * m_a_kg) / (1.0 + b * m_a_kg)


def mass_fraction_to_molality(
    w_b: float,
    solute_molar_mass_g_per_mol: float,
) -> float:
    """Convert binary solute mass fraction w_B in [0, 1) to molality b_B (mol/kg)."""
    w = _require_finite_float(w_b, "w_b")
    mm_b = _require_finite_float(solute_molar_mass_g_per_mol, "solute_molar_mass_g_per_mol")
    if not (0.0 <= w < 1.0):
        raise ValueError("w_b must be in [0, 1) (pure solute has zero solvent mass).")
    if not (1.0 <= mm_b <= 1e5):
        raise ValueError("solute_molar_mass_g_per_mol must be in [1.0, 1e5].")
    return w / ((1.0 - w) * (mm_b / 1000.0))


if __name__ == "__main__":
    sol = compute_concentrations_binary(1.5, 25.0, 60.0, 18.0, 1.08)
    print("Hypothetical binary solution:", sol)
    print("Round-trip b from c:", molarity_to_molality(sol["molar_concentration_mol_per_l"], 1.08, 60.0))
