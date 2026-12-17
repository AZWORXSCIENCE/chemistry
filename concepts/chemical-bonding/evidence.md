# Evidence and Provenance — Chemical Bonding

- **Concept ID:** `chemistry.fundamentals.chemical-bonding`
- **Version:** `0.1.0`
- **Validation Level:** `L0` (Preliminary Research Draft)
- **License Status:** `NOASSERTION`

## 1. Scientific Claim-to-Source Mapping

| Scientific Claim / Quantity | Primary Reference Key(s) | Exact Locator |
| :--- | :--- | :--- |
| Electron-pair bond, octet rule, lone pairs, polar-nonpolar continuum | `lewis_1916` | `J. Am. Chem. Soc.` 38(4), pp. 762–785 |
| Electronegativity difference, resonance, ionic-covalent continuum | `pauling_1932` | `J. Am. Chem. Soc.` 54(9), pp. 3570–3582 |
| VSEPR model foundations, domain repulsion hierarchy, scope limits | `gillespie_nyholm_1957`, `gillespie_2008` | `Q. Rev. Chem. Soc.` 11, p. 339; `Coord. Chem. Rev.` 252, pp. 1315–1327 |
| Evidence-based IUPAC definition of the hydrogen bond | `arunan_iupac_2011` | `Pure Appl. Chem.` 83(8), pp. 1637–1641, Sec. 2 |
| Quantum-chemical critique of Lewis/octet/hypervalency/dative models | `zhao_frenking_2019` | `Chem. Rev.` 119(14), pp. 8781–8845, Sec. 2–9 |
| Definitions of covalent bond, Lewis formula, hydrogen bond, van der Waals forces | `iupac_goldbook_2025` | Gold Book v5.0.0: `C01384`, `L03513`, `H02899`, `V06597` |
| Exact constants e and c establishing 1 D = 10⁻²¹/(c/m s⁻¹) C m | `mohr_codata_2025` | CODATA 2022 (`J. Phys. Chem. Ref. Data` 54, 033105) |

## 2. Research Methodology

Foundational bonding literature (Lewis 1916, Pauling 1932, Gillespie & Nyholm 1957, Gillespie 2008), modern IUPAC recommendations (2011 hydrogen bond; 2025 Gold Book), and quantum-chemical reviews (Zhao et al. 2019) were verified on 2026-12-17. Explanations synthesize localized models alongside their explicit quantum limitations in both English and Indonesian.

## 3. Verification Performed and Unexecuted Checks

- **Executed in research sandbox (2026-12-17):** Core Schema 1.1.0 `Draft202012Validator` check (0 errors); exact 50-digit `Decimal` verification of 1 D = 3.335 640 951 981 5205 × 10⁻³⁰ C m and dipole benchmark (4.005 441 585 × 10⁻³⁰ C m = 1.200 801 D); prototype validation of `formal_charge`, `bond_polarity_and_dipole`, and `vsepr_geometry` across normal, boundary, and invalid cases (3/3 invalid checks raised `ValueError`).
- **Unexecuted:** Repository `validator.py` CLI check and standalone CI execution of `test_cases.json`.

## 4. Remaining Uncertainties and Known Limitations

Introductory VSEPR does not predict transition-metal coordination shapes or relativistic lone-pair exceptions; Pauling's ionic-character formula is an empirical fit rather than a quantum observable; point-charge dipole models approximate continuous molecular electron densities.

## 5. AI Assistance Disclosure and Pending Human Review

Drafted with AI multidisciplinary research assistance under Mission 07 instructions. Independent qualified human scientific review (L3/L4) and formal license audit remain deferred and are not claimed.
