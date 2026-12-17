# Evidence and Provenance — Solution Concentration

- **Concept ID:** `chemistry.quantitative.solution-concentration`
- **Version:** `0.1.0`
- **Validation Level:** `L0` (Preliminary Research Draft)
- **License Status:** `NOASSERTION`

## 1. Scientific Claim-to-Source Mapping

| Scientific Claim / Quantity | Primary Reference Key(s) | Exact Locator |
| :--- | :--- | :--- |
| Formal definitions of solution, amount concentration, molality, mass fraction, amount fraction | `iupac_goldbook_2025` | Gold Book v5.0.0: `S05746`, `A00295`, `M03970`, `M03722`, `A00296` |
| Preferred IUPAC symbols (c_B, b_B, w_B, x_B), coherent SI units, quantity calculus | `brett_greenbook_2023`, `cohen_greenbook_2007` | Green Book 4th Ed. Abridged (2023); 3rd Ed. (2007) Sec. 1.1 & 2.10 |
| SI base unit `mol` and derived unit mol m⁻³ conventions | `bipm_si_brochure_2019` | 9th SI Brochure (2019), Sec. 2.2 |
| Conceptual distinction among molarity, molality, mass %, mole fraction, colligative motivation | `openstax_chem2e_2019` | Chapters 3 (Sec. 3.3–3.4) and 11 (Sec. 11.1, 11.4) |

## 2. Research Methodology

IUPAC Green Book (3rd and 4th Abridged editions), Gold Book v5.0.0, and BIPM 9th SI Brochure concentration definitions were verified on 2026-12-17. Binary interconversion identities were derived algebraically from first-principles definitions without invoking volume additivity, using strictly hypothetical abstract models in both English and Indonesian.

## 3. Verification Performed and Unexecuted Checks

- **Executed in research sandbox (2026-12-17):** Core Schema 1.1.0 `Draft202012Validator` (0 errors); exact rational verification of two hypothetical binary solutions plus pure-solvent boundary and round-trip interconversions (`molarity_to_molality`, `molality_to_molarity`, `molality_to_mole_fraction`, `mass_fraction_to_molality`, max residual 8.88 × 10⁻¹⁶); invalid-input rejections passed (3/3 raised `ValueError`).
- **Unexecuted:** Repository `validator.py` CLI check and CI execution of `test_cases.json`.

## 4. Remaining Uncertainties, Safety Boundary, and Limitations

Contains zero real-world solution preparation instructions, dilution recipes, or reagent handling guidance. Assumes single-phase binary non-dissociating systems at fixed temperature and pressure; electrolyte ionic dissociation and thermodynamic activity coefficients are deferred to advanced modules.

## 5. AI Assistance Disclosure and Pending Human Review

Drafted with AI multidisciplinary research assistance under Mission 07 instructions. Independent qualified human scientific review (L3/L4) and formal license clearance remain deferred and are not claimed.
