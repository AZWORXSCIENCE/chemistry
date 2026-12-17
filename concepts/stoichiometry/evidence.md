# Evidence and Provenance — Stoichiometry and Mole Ratios

- **Concept ID:** `chemistry.quantitative.stoichiometry`
- **Version:** `0.1.0`
- **Validation Level:** `L0` (Preliminary Research Draft)
- **License Status:** `NOASSERTION`

## 1. Scientific Claim-to-Source Mapping

| Scientific Claim / Quantity | Primary Reference Key(s) | Exact Locator |
| :--- | :--- | :--- |
| Exact Avogadro constant N_A = 6.022 140 76 × 10²³ mol⁻¹ and mole definition | `bipm_si_brochure_2019`, `bipm_mole_mep_2025`, `marquardt_mole_2018` | SI Brochure 9th Ed. Sec. 2.2; App. 2 (May 2025) Sec. 2; `Pure Appl. Chem.` 90(1), pp. 175–180 |
| Post-2019 molar mass constant M_u = 1.000 000 001 05(31) × 10⁻³ kg mol⁻¹ and M(12C) | `bipm_mole_mep_2025`, `mohr_codata_2025` | App. 2 (May 2025) Sec. 4; CODATA 2022 (`allascii.txt`) |
| Quantity calculus and molar mass definition M_B = m_B / n_B | `brett_greenbook_2023` | 4th Ed. Abridged (2023) |
| Formal definitions of amount of substance, Avogadro constant, stoichiometry, extent of reaction | `iupac_goldbook_2025` | Gold Book v5.0.0: `A00297`, `A00543`, `S06026`, `E02283` |

## 2. Research Methodology

Post-2019 BIPM SI mole metrology (9th SI Brochure and CCQM May 2025 *mise en pratique*), CODATA 2022 physical constants, and IUPAC Green/Gold Book definitions were directly verified on 2026-12-17. Quantitative examples were constructed strictly from fictional symbolic entities (`A`, `B`, `C`, `D`, `Z`) to avoid practical chemical production calculations.

## 3. Verification Performed and Unexecuted Checks

- **Executed in research sandbox (2026-12-17):** Core Schema 1.1.0 `Draft202012Validator` (0 errors); 50-digit `Decimal` verification of N_A × m_u vs. CODATA 2022 M_u (relative diff 1.56 × 10⁻¹², well inside u_r = 3.1 × 10⁻¹⁰); prototype execution of `particle_mole_mass_convert` and `abstract_stoichiometric_model` confirming exact 0.0 g mass-conservation residual and invalid-input rejection (3/3 raised `ValueError`).
- **Unexecuted:** Repository `validator.py` CLI check and CI test run of `test_cases.json`.

## 4. Remaining Uncertainties and Known Limitations

Assumes closed, complete, single-step abstract conversion without thermodynamic equilibrium, reaction kinetics, or real-world impurity losses; classroom conversions approximate M_u ≈ 1 g mol⁻¹ (~1.05 × 10⁻⁹ relative offset).

## 5. AI Assistance Disclosure and Pending Human Review

Drafted with AI multidisciplinary research assistance under Mission 07 instructions. Independent qualified human scientific review (L3/L4) and formal license clearance remain deferred and are not claimed.
