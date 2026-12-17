"""Deterministic computational examples for chemistry.fundamentals.atomic-structure.

Uses Python standard library only. All inputs are finite, bounded, and validated.
Constants follow BIPM 9th SI Brochure (2019) and CODATA 2022 (Mohr et al., 2025).
"""

from __future__ import annotations

import math
from typing import Dict, List, Sequence, Tuple

ELEMENTARY_CHARGE_C: float = 1.602176634e-19  # C (exact, BIPM 2019)
RYDBERG_ENERGY_EV: float = 13.605693122990514  # eV (CODATA 2022: R_inf * h * c / e)
MAX_ATOMIC_NUMBER: int = 118
MAX_MASS_NUMBER: int = 350
MIN_ION_CHARGE: int = -10
MAX_ISOTOPIC_MASS_U: float = 400.0

_MADELUNG_SUBSHELLS: Tuple[Tuple[int, int, str, int], ...] = (
    (1, 0, "1s", 2),
    (2, 0, "2s", 2),
    (2, 1, "2p", 6),
    (3, 0, "3s", 2),
    (3, 1, "3p", 6),
    (4, 0, "4s", 2),
    (3, 2, "3d", 10),
    (4, 1, "4p", 6),
    (5, 0, "5s", 2),
    (4, 2, "4d", 10),
    (5, 1, "5p", 6),
    (6, 0, "6s", 2),
    (4, 3, "4f", 14),
    (5, 2, "5d", 10),
    (6, 1, "6p", 6),
    (7, 0, "7s", 2),
    (5, 3, "5f", 14),
    (6, 2, "6d", 10),
    (7, 1, "7p", 6),
)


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


def subatomic_counts(
    atomic_number_z: int,
    mass_number_a: int,
    charge_e: int = 0,
) -> Dict[str, object]:
    """Compute proton, neutron, and electron counts and SI electric charge (C)."""
    z = _require_int(atomic_number_z, "atomic_number_z")
    a = _require_int(mass_number_a, "mass_number_a")
    q = _require_int(charge_e, "charge_e")
    if not (1 <= z <= MAX_ATOMIC_NUMBER):
        raise ValueError(f"atomic_number_z must be in [1, {MAX_ATOMIC_NUMBER}], got {z}.")
    if not (z <= a <= MAX_MASS_NUMBER):
        raise ValueError(f"mass_number_a must be in [{z}, {MAX_MASS_NUMBER}], got {a}.")
    if not (MIN_ION_CHARGE <= q <= z):
        raise ValueError(f"charge_e must be in [{MIN_ION_CHARGE}, {z}], got {q}.")
    electrons = z - q
    neutrons = a - z
    species_type = "neutral_atom" if q == 0 else ("cation" if q > 0 else "anion")
    return {
        "protons": z,
        "neutrons": neutrons,
        "electrons": electrons,
        "charge_e": q,
        "net_charge_c": q * ELEMENTARY_CHARGE_C,
        "species_type": species_type,
    }


def relative_atomic_mass(
    isotopic_masses_u: Sequence[float],
    fractional_abundances: Sequence[float],
    abundance_sum_tol: float = 1e-6,
) -> float:
    """Compute dimensionless relative atomic mass A_r from isotopic masses and fractions."""
    tol = _require_finite_float(abundance_sum_tol, "abundance_sum_tol")
    if tol <= 0.0 or tol > 1e-2:
        raise ValueError("abundance_sum_tol must be in (0, 1e-2].")
    if not isinstance(isotopic_masses_u, (list, tuple)) or not isinstance(
        fractional_abundances, (list, tuple)
    ):
        raise TypeError("isotopic_masses_u and fractional_abundances must be sequences.")
    if len(isotopic_masses_u) == 0 or len(isotopic_masses_u) != len(fractional_abundances):
        raise ValueError("Input sequences must be non-empty and of equal length.")
    total_abundance = 0.0
    weighted_sum = 0.0
    for idx, (m_raw, x_raw) in enumerate(zip(isotopic_masses_u, fractional_abundances)):
        m = _require_finite_float(m_raw, f"isotopic_masses_u[{idx}]")
        x = _require_finite_float(x_raw, f"fractional_abundances[{idx}]")
        if not (0.0 < m <= MAX_ISOTOPIC_MASS_U):
            raise ValueError(f"isotopic_masses_u[{idx}] must be in (0, {MAX_ISOTOPIC_MASS_U}].")
        if not (0.0 <= x <= 1.0):
            raise ValueError(f"fractional_abundances[{idx}] must be in [0, 1].")
        total_abundance += x
        weighted_sum += m * x
    if abs(total_abundance - 1.0) > tol:
        raise ValueError(
            f"fractional_abundances must sum to 1.0 within {tol}, got {total_abundance:.12f}."
        )
    return weighted_sum


def aufbau_electron_configuration(electron_count: int) -> List[Tuple[str, int]]:
    """Idealized Madelung (n+l) filling for 1 <= electron_count <= 118.

    Note: Does not model experimental d-block or f-block ground-state exceptions.
    """
    n_e = _require_int(electron_count, "electron_count")
    if not (1 <= n_e <= MAX_ATOMIC_NUMBER):
        raise ValueError(f"electron_count must be in [1, {MAX_ATOMIC_NUMBER}], got {n_e}.")
    remaining = n_e
    config: List[Tuple[str, int]] = []
    for _, _, label, cap in _MADELUNG_SUBSHELLS:
        if remaining <= 0:
            break
        fill = min(remaining, cap)
        config.append((label, fill))
        remaining -= fill
    return config


def bohr_hydrogenic_energy_ev(
    principal_quantum_number_n: int,
    nuclear_charge_z: int = 1,
) -> float:
    """Bohr energy E_n (eV) for an isolated one-electron ion (infinite nuclear mass)."""
    n = _require_int(principal_quantum_number_n, "principal_quantum_number_n")
    z = _require_int(nuclear_charge_z, "nuclear_charge_z")
    if not (1 <= n <= 100):
        raise ValueError(f"principal_quantum_number_n must be in [1, 100], got {n}.")
    if not (1 <= z <= MAX_ATOMIC_NUMBER):
        raise ValueError(f"nuclear_charge_z must be in [1, {MAX_ATOMIC_NUMBER}], got {z}.")
    return -(z * z) * RYDBERG_ENERGY_EV / (n * n)


if __name__ == "__main__":
    print("Fictional anion (Z=8, A=18, q=-2):", subatomic_counts(8, 18, -2))
    print("Fictional Element Q A_r:", relative_atomic_mass([19.992, 21.991], [0.75, 0.25]))
    print("Idealized Aufbau (17 e-):", aufbau_electron_configuration(17))
    print("Bohr H (n=1, Z=1) [eV]:", bohr_hydrogenic_energy_ev(1, 1))
