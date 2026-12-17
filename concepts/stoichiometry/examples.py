"""Deterministic computational examples for chemistry.quantitative.stoichiometry.

Uses Python standard library only. Employs exact BIPM 2019 Avogadro constant and
strictly fictional symbolic substances and reactions.
"""

from __future__ import annotations

import math
from typing import Dict, Optional

AVOGADRO_CONSTANT_PER_MOL: float = 6.02214076e23  # exact mol^-1 (BIPM 9th SI Brochure)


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


def particle_mole_mass_convert(
    molar_mass_g_per_mol: float,
    *,
    mass_g: Optional[float] = None,
    amount_mol: Optional[float] = None,
    particle_count: Optional[float] = None,
) -> Dict[str, float]:
    """Convert among mass (g, kg), amount of substance (mol), and particle count (1)."""
    mm = _require_finite_float(molar_mass_g_per_mol, "molar_mass_g_per_mol")
    if not (0.5 <= mm <= 1e5):
        raise ValueError(f"molar_mass_g_per_mol must be in [0.5, 1e5], got {mm}.")
    if sum([mass_g is not None, amount_mol is not None, particle_count is not None]) != 1:
        raise ValueError("Provide exactly one of mass_g, amount_mol, or particle_count.")
    if mass_g is not None:
        m = _require_finite_float(mass_g, "mass_g")
        if not (0.0 <= m <= 1e12):
            raise ValueError(f"mass_g must be in [0, 1e12], got {m}.")
        n = m / mm
        n_particles = n * AVOGADRO_CONSTANT_PER_MOL
    elif amount_mol is not None:
        n = _require_finite_float(amount_mol, "amount_mol")
        if not (0.0 <= n <= 1e12):
            raise ValueError(f"amount_mol must be in [0, 1e12], got {n}.")
        m = n * mm
        n_particles = n * AVOGADRO_CONSTANT_PER_MOL
    else:
        n_particles = _require_finite_float(particle_count, "particle_count")
        if not (0.0 <= n_particles <= 1e35):
            raise ValueError(f"particle_count must be in [0, 1e35], got {n_particles}.")
        n = n_particles / AVOGADRO_CONSTANT_PER_MOL
        m = n * mm
    return {
        "molar_mass_g_per_mol": mm,
        "amount_mol": n,
        "mass_g": m,
        "mass_kg": m / 1000.0,
        "particle_count": n_particles,
    }


def abstract_stoichiometric_model(
    reactant_stoich: Dict[str, int],
    product_stoich: Dict[str, int],
    initial_moles_mol: Dict[str, float],
    molar_masses_g_per_mol: Optional[Dict[str, float]] = None,
    tie_rel_tol: float = 1e-12,
    mass_balance_tol: float = 1e-6,
) -> Dict[str, object]:
    """Compute limiting species, max extent xi_max (mol), final moles, and mass check."""
    if (
        not isinstance(reactant_stoich, dict)
        or not isinstance(product_stoich, dict)
        or not isinstance(initial_moles_mol, dict)
    ):
        raise TypeError("Stoichiometry and initial_moles_mol inputs must be dicts.")
    if not reactant_stoich or not product_stoich:
        raise ValueError("reactant_stoich and product_stoich must be non-empty.")
    if set(reactant_stoich.keys()) & set(product_stoich.keys()):
        raise ValueError("Reactant and product species keys must be disjoint.")
    all_species = set(reactant_stoich.keys()) | set(product_stoich.keys())
    for sp, nu in list(reactant_stoich.items()) + list(product_stoich.items()):
        c = _require_int(nu, f"stoich[{sp}]")
        if not (1 <= c <= 100):
            raise ValueError(f"Stoichiometric coefficient for {sp} must be in [1, 100].")
    for sp in initial_moles_mol:
        if sp not in all_species:
            raise ValueError(f"Unknown species in initial_moles_mol: {sp}.")
    n0: Dict[str, float] = {}
    for sp in all_species:
        val = _require_finite_float(initial_moles_mol.get(sp, 0.0), f"initial_moles_mol[{sp}]")
        if not (0.0 <= val <= 1e9):
            raise ValueError(f"initial_moles_mol[{sp}] must be in [0, 1e9], got {val}.")
        n0[sp] = val
    extents = {sp: n0[sp] / reactant_stoich[sp] for sp in reactant_stoich}
    xi_max = min(extents.values())
    limiting = sorted(
        sp
        for sp, xi_val in extents.items()
        if math.isclose(xi_val, xi_max, rel_tol=tie_rel_tol, abs_tol=1e-15)
    )
    final_moles: Dict[str, float] = {}
    for sp, nu in reactant_stoich.items():
        rem = n0[sp] - nu * xi_max
        final_moles[sp] = 0.0 if abs(rem) <= 1e-15 * max(1.0, n0[sp]) else rem
    for sp, nu in product_stoich.items():
        final_moles[sp] = n0[sp] + nu * xi_max
    result: Dict[str, object] = {
        "max_extent_mol": xi_max,
        "limiting_species": limiting,
        "final_moles_mol": final_moles,
    }
    if molar_masses_g_per_mol is not None:
        if not isinstance(molar_masses_g_per_mol, dict) or set(molar_masses_g_per_mol.keys()) != all_species:
            raise ValueError("molar_masses_g_per_mol must supply values for all species.")
        mm_map = {}
        for sp in all_species:
            mm = _require_finite_float(molar_masses_g_per_mol[sp], f"molar_masses[{sp}]")
            if not (0.5 <= mm <= 1e5):
                raise ValueError(f"molar_masses[{sp}] must be in [0.5, 1e5].")
            mm_map[sp] = mm
        lhs_m = sum(nu * mm_map[sp] for sp, nu in reactant_stoich.items())
        rhs_m = sum(nu * mm_map[sp] for sp, nu in product_stoich.items())
        if abs(lhs_m - rhs_m) > mass_balance_tol * max(lhs_m, rhs_m):
            raise ValueError(
                f"Molar masses violate reaction mass conservation: {lhs_m} != {rhs_m} g/mol."
            )
        init_mass = sum(n0[sp] * mm_map[sp] for sp in all_species)
        final_mass = sum(final_moles[sp] * mm_map[sp] for sp in all_species)
        result["initial_total_mass_g"] = init_mass
        result["final_total_mass_g"] = final_mass
        result["mass_conservation_residual_g"] = abs(final_mass - init_mass)
    return result


if __name__ == "__main__":
    print("Fictional Substance Z:", particle_mole_mass_convert(50.0, mass_g=125.0))
    print(
        "Fictional Reaction 2A + 3B -> C + 2D:",
        abstract_stoichiometric_model(
            {"A": 2, "B": 3},
            {"C": 1, "D": 2},
            {"A": 5.0, "B": 6.0},
            {"A": 20.0, "B": 30.0, "C": 50.0, "D": 40.0},
        ),
    )
