"""Deterministic computational examples for chemistry.fundamentals.chemical-bonding.

Uses Python standard library only. Implements formal charge bookkeeping,
Pauling continuous bond polarity + dipole moments, and introductory AX_mE_n VSEPR.
"""

from __future__ import annotations

import math
from typing import Dict, Optional, Tuple

ELEMENTARY_CHARGE_C: float = 1.602176634e-19  # C (exact, BIPM 2019)
SPEED_OF_LIGHT_M_S: float = 299792458.0  # m s^-1 (exact, BIPM 2019)
DEBYE_IN_C_M: float = 1e-21 / SPEED_OF_LIGHT_M_S  # C m per Debye

_TETRAHEDRAL_DEG: float = math.degrees(math.acos(-1.0 / 3.0))

_VSEPR_TABLE: Dict[Tuple[int, int], Dict[str, object]] = {
    (2, 0): {"axe": "AX2", "electron_geometry": "linear", "molecular_geometry": "linear", "ideal_angles_deg": [180.0]},
    (3, 0): {"axe": "AX3", "electron_geometry": "trigonal_planar", "molecular_geometry": "trigonal_planar", "ideal_angles_deg": [120.0]},
    (2, 1): {"axe": "AX2E", "electron_geometry": "trigonal_planar", "molecular_geometry": "bent", "ideal_angles_deg": [120.0], "compression_note": "< 120 deg"},
    (4, 0): {"axe": "AX4", "electron_geometry": "tetrahedral", "molecular_geometry": "tetrahedral", "ideal_angles_deg": [_TETRAHEDRAL_DEG]},
    (3, 1): {"axe": "AX3E", "electron_geometry": "tetrahedral", "molecular_geometry": "trigonal_pyramidal", "ideal_angles_deg": [_TETRAHEDRAL_DEG], "compression_note": "< 109.5 deg"},
    (2, 2): {"axe": "AX2E2", "electron_geometry": "tetrahedral", "molecular_geometry": "bent", "ideal_angles_deg": [_TETRAHEDRAL_DEG], "compression_note": "<< 109.5 deg"},
    (5, 0): {"axe": "AX5", "electron_geometry": "trigonal_bipyramidal", "molecular_geometry": "trigonal_bipyramidal", "ideal_angles_deg": [90.0, 120.0]},
    (4, 1): {"axe": "AX4E", "electron_geometry": "trigonal_bipyramidal", "molecular_geometry": "seesaw", "ideal_angles_deg": [90.0, 120.0], "compression_note": "< 90 deg, < 120 deg"},
    (3, 2): {"axe": "AX3E2", "electron_geometry": "trigonal_bipyramidal", "molecular_geometry": "t_shaped", "ideal_angles_deg": [90.0], "compression_note": "< 90 deg"},
    (2, 3): {"axe": "AX2E3", "electron_geometry": "trigonal_bipyramidal", "molecular_geometry": "linear", "ideal_angles_deg": [180.0]},
    (6, 0): {"axe": "AX6", "electron_geometry": "octahedral", "molecular_geometry": "octahedral", "ideal_angles_deg": [90.0]},
    (5, 1): {"axe": "AX5E", "electron_geometry": "octahedral", "molecular_geometry": "square_pyramidal", "ideal_angles_deg": [90.0], "compression_note": "< 90 deg"},
    (4, 2): {"axe": "AX4E2", "electron_geometry": "octahedral", "molecular_geometry": "square_planar", "ideal_angles_deg": [90.0]},
}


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


def formal_charge(
    valence_electrons: int,
    nonbonding_electrons: int,
    bonding_electrons: int,
) -> int:
    """Compute Lewis formal charge q_f = V - N_nb - N_b / 2."""
    v = _require_int(valence_electrons, "valence_electrons")
    n_nb = _require_int(nonbonding_electrons, "nonbonding_electrons")
    n_b = _require_int(bonding_electrons, "bonding_electrons")
    if not (0 <= v <= 18):
        raise ValueError(f"valence_electrons must be in [0, 18], got {v}.")
    if not (0 <= n_nb <= 24):
        raise ValueError(f"nonbonding_electrons must be in [0, 24], got {n_nb}.")
    if not (0 <= n_b <= 24) or (n_b % 2 != 0):
        raise ValueError(f"bonding_electrons must be an even integer in [0, 24], got {n_b}.")
    return v - n_nb - (n_b // 2)


def bond_polarity_and_dipole(
    chi_a: float,
    chi_b: float,
    partial_charge_e: Optional[float] = None,
    bond_length_pm: Optional[float] = None,
) -> Dict[str, object]:
    """Evaluate Pauling delta_chi, continuous ionic fraction, and optional bond dipole."""
    xa = _require_finite_float(chi_a, "chi_a")
    xb = _require_finite_float(chi_b, "chi_b")
    if not (0.5 <= xa <= 4.5) or not (0.5 <= xb <= 4.5):
        raise ValueError("Electronegativity values chi_a, chi_b must lie in [0.5, 4.5].")
    delta_chi = abs(xa - xb)
    pauling_ionic_fraction = 1.0 - math.exp(-0.25 * delta_chi * delta_chi)
    if delta_chi < 0.4:
        heuristic_class = "predominantly_nonpolar_covalent"
    elif delta_chi < 1.7:
        heuristic_class = "polar_covalent"
    else:
        heuristic_class = "predominantly_ionic"
    result: Dict[str, object] = {
        "delta_chi": delta_chi,
        "pauling_fractional_ionic_character": pauling_ionic_fraction,
        "heuristic_bond_class": heuristic_class,
    }
    if (partial_charge_e is None) != (bond_length_pm is None):
        raise ValueError("Provide both partial_charge_e and bond_length_pm, or neither.")
    if partial_charge_e is not None and bond_length_pm is not None:
        q_e = _require_finite_float(partial_charge_e, "partial_charge_e")
        r_pm = _require_finite_float(bond_length_pm, "bond_length_pm")
        if not (0.0 <= q_e <= 4.0):
            raise ValueError("partial_charge_e must be in [0.0, 4.0].")
        if not (10.0 <= r_pm <= 1000.0):
            raise ValueError("bond_length_pm must be in [10.0, 1000.0] pm.")
        mu_cm = (q_e * ELEMENTARY_CHARGE_C) * (r_pm * 1e-12)
        mu_debye = mu_cm / DEBYE_IN_C_M
        result["dipole_moment_c_m"] = mu_cm
        result["dipole_moment_debye"] = mu_debye
    return result


def vsepr_geometry(bonding_domains: int, lone_pairs: int) -> Dict[str, object]:
    """Return introductory VSEPR electron-domain and molecular geometry for SN 2..6."""
    nb = _require_int(bonding_domains, "bonding_domains")
    nl = _require_int(lone_pairs, "lone_pairs")
    if (nb, nl) not in _VSEPR_TABLE:
        raise ValueError(
            f"Unsupported (bonding_domains={nb}, lone_pairs={nl}) for introductory AXmEn VSEPR."
        )
    out = dict(_VSEPR_TABLE[(nb, nl)])
    out["steric_number"] = nb + nl
    out["bonding_domains"] = nb
    out["lone_pairs"] = nl
    return out


if __name__ == "__main__":
    print("Formal charge (V=5, N_nb=0, N_b=8):", formal_charge(5, 0, 8))
    print("Abstract polar bond:", bond_polarity_and_dipole(2.1, 3.0, 0.20, 125.0))
    print("VSEPR AX2E2:", vsepr_geometry(2, 2))
