"""Deterministic computational examples for chemistry.fundamentals.periodic-trends.

Uses Python standard library only. Models Slater (1930) Z_eff (1 <= Z, N_e <= 36),
IUPAC periodic table coordinates (1 <= Z <= 118), and Allen (1989) electronegativity.
"""

from __future__ import annotations

import math
from typing import Dict, Optional, Tuple

_MADELUNG_UP_TO_36: Tuple[Tuple[str, int], ...] = (
    ("1s", 2),
    ("2s", 2),
    ("2p", 6),
    ("3s", 2),
    ("3p", 6),
    ("4s", 2),
    ("3d", 10),
    ("4p", 6),
)

_SLATER_GROUPS_UP_TO_36: Tuple[Tuple[str, int, str], ...] = (
    ("1s", 1, "s"),
    ("2s2p", 2, "sp"),
    ("3s3p", 3, "sp"),
    ("3d", 3, "d"),
    ("4s4p", 4, "sp"),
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


def slater_zeff_outermost(
    atomic_number_z: int,
    electron_count: Optional[int] = None,
) -> Dict[str, object]:
    """Compute Slater (1930) screening constant sigma and Z_eff for the outermost electron.

    Bounded to 1 <= Z <= 36 and 1 <= electron_count <= 36 using idealized Madelung filling.
    """
    z = _require_int(atomic_number_z, "atomic_number_z")
    n_e = z if electron_count is None else _require_int(electron_count, "electron_count")
    if not (1 <= z <= 36):
        raise ValueError(f"atomic_number_z must be in [1, 36] for this Slater model, got {z}.")
    if not (1 <= n_e <= 36):
        raise ValueError(f"electron_count must be in [1, 36] for this Slater model, got {n_e}.")
    remaining = n_e
    occ: Dict[str, int] = {"1s": 0, "2s2p": 0, "3s3p": 0, "3d": 0, "4s4p": 0}
    for label, cap in _MADELUNG_UP_TO_36:
        if remaining <= 0:
            break
        fill = min(remaining, cap)
        remaining -= fill
        if label == "1s":
            occ["1s"] += fill
        elif label in ("2s", "2p"):
            occ["2s2p"] += fill
        elif label in ("3s", "3p"):
            occ["3s3p"] += fill
        elif label == "3d":
            occ["3d"] += fill
        else:
            occ["4s4p"] += fill
    target_idx = max(i for i, (g, _, _) in enumerate(_SLATER_GROUPS_UP_TO_36) if occ[g] > 0)
    target_name, target_n, target_type = _SLATER_GROUPS_UP_TO_36[target_idx]
    same_group_others = occ[target_name] - 1
    sigma = 0.0
    if target_name == "1s":
        sigma += 0.30 * same_group_others
    else:
        sigma += 0.35 * same_group_others
        if target_type == "sp":
            for i in range(target_idx):
                g_name, g_n, _ = _SLATER_GROUPS_UP_TO_36[i]
                if g_n == target_n - 1:
                    sigma += 0.85 * occ[g_name]
                elif g_n <= target_n - 2:
                    sigma += 1.00 * occ[g_name]
        else:
            for i in range(target_idx):
                g_name, _, _ = _SLATER_GROUPS_UP_TO_36[i]
                sigma += 1.00 * occ[g_name]
    z_eff = z - sigma
    return {
        "atomic_number_z": z,
        "electron_count": n_e,
        "outermost_group": target_name,
        "screening_constant_sigma": round(sigma, 10),
        "effective_nuclear_charge_zeff": round(z_eff, 10),
    }


def periodic_position_iupac(atomic_number_z: int) -> Dict[str, object]:
    """Return IUPAC period (1-7), group (1-18 or None for f-block rows), and block."""
    z = _require_int(atomic_number_z, "atomic_number_z")
    if not (1 <= z <= 118):
        raise ValueError(f"atomic_number_z must be in [1, 118], got {z}.")
    if z == 1:
        return {"z": 1, "period": 1, "group": 1, "block": "s"}
    if z == 2:
        return {"z": 2, "period": 1, "group": 18, "block": "s"}
    if 3 <= z <= 10:
        offset = z - 2
        group = offset if offset <= 2 else offset + 10
        return {"z": z, "period": 2, "group": group, "block": "s" if group <= 2 else "p"}
    if 11 <= z <= 18:
        offset = z - 10
        group = offset if offset <= 2 else offset + 10
        return {"z": z, "period": 3, "group": group, "block": "s" if group <= 2 else "p"}
    if 19 <= z <= 36:
        group = z - 18
        block = "s" if group <= 2 else ("d" if group <= 12 else "p")
        return {"z": z, "period": 4, "group": group, "block": block}
    if 37 <= z <= 54:
        group = z - 36
        block = "s" if group <= 2 else ("d" if group <= 12 else "p")
        return {"z": z, "period": 5, "group": group, "block": block}
    if 55 <= z <= 86:
        if z <= 56:
            return {"z": z, "period": 6, "group": z - 54, "block": "s"}
        if 57 <= z <= 71:
            return {"z": z, "period": 6, "group": None, "block": "f", "series": "lanthanoid_f_block_note"}
        group = z - 68
        return {"z": z, "period": 6, "group": group, "block": "d" if group <= 12 else "p"}
    if z <= 88:
        return {"z": z, "period": 7, "group": z - 86, "block": "s"}
    if 89 <= z <= 103:
        return {"z": z, "period": 7, "group": None, "block": "f", "series": "actinoid_f_block_note"}
    group = z - 100
    return {"z": z, "period": 7, "group": group, "block": "d" if group <= 12 else "p"}


def allen_electronegativity(
    n_s: int,
    eps_s_ev: float,
    n_p: int,
    eps_p_ev: float,
    scale_factor_ev_inv: float = 0.169,
) -> Dict[str, float]:
    """Compute Allen (1989) valence configuration energy (eV) and Pauling-scaled chi."""
    ns = _require_int(n_s, "n_s")
    np_ = _require_int(n_p, "n_p")
    es = _require_finite_float(eps_s_ev, "eps_s_ev")
    ep = _require_finite_float(eps_p_ev, "eps_p_ev")
    k = _require_finite_float(scale_factor_ev_inv, "scale_factor_ev_inv")
    if not (0 <= ns <= 2) or not (0 <= np_ <= 6) or (ns + np_ == 0):
        raise ValueError("n_s must be in [0, 2], n_p in [0, 6], and n_s + n_p >= 1.")
    if ns > 0 and not (0.0 < es <= 100.0):
        raise ValueError("eps_s_ev must be in (0, 100] when n_s > 0.")
    if np_ > 0 and not (0.0 < ep <= 100.0):
        raise ValueError("eps_p_ev must be in (0, 100] when n_p > 0.")
    if (ns == 0 and es < 0.0) or (np_ == 0 and ep < 0.0):
        raise ValueError("Energies cannot be negative.")
    if not (0.0 < k <= 10.0):
        raise ValueError("scale_factor_ev_inv must be in (0, 10].")
    ce_ev = (ns * es + np_ * ep) / (ns + np_)
    return {
        "configuration_energy_ev": ce_ev,
        "allen_electronegativity_pauling_scaled": k * ce_ev,
    }


if __name__ == "__main__":
    print("Slater Z_eff (Z=9, neutral):", slater_zeff_outermost(9))
    print("Slater Z_eff (isoelectronic Z=12, N_e=10):", slater_zeff_outermost(12, 10))
    print("IUPAC position Z=26:", periodic_position_iupac(26))
    print("Hypothetical Allen EN:", allen_electronegativity(2, 20.0, 4, 12.0))
