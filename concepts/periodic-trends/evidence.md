# Evidence and Provenance — Periodic Table and Trends

- **Concept ID:** `chemistry.fundamentals.periodic-trends`
- **Version:** `0.1.0`
- **Validation Level:** `L0` (Preliminary Research Draft)
- **License Status:** `NOASSERTION`

## 1. Scientific Claim-to-Source Mapping

| Scientific Claim / Quantity | Primary Reference Key(s) | Exact Locator |
| :--- | :--- | :--- |
| IUPAC 1–18 periodic table group numbering and 118-element layout | `fluck_1988`, `iupac_ptable_2022` | `Pure Appl. Chem.` 60(3), pp. 431–436; IUPAC Table (4 May 2022) |
| Formal definitions of electronegativity, ionization energy, electron affinity | `iupac_goldbook_2025` | Gold Book v5.0.0: `E01990`, `I03199`, `E01977` |
| Semi-empirical Slater screening constants and SCF screening revisions | `slater_1930`, `clementi_raimondi_1963` | `Phys. Rev.` 36(1), pp. 57–64; `J. Chem. Phys.` 38(11), pp. 2686–2689 |
| Crystallographic covalent radii, effective ionic radii, and main-group vdW radii | `cordero_2008`, `shannon_1976`, `mantina_2009` | `Dalton Trans.` (21), pp. 2832–2838; `Acta Cryst. A` 32, pp. 751–767; `J. Phys. Chem. A` 113, pp. 5806–5812 |
| Spectroscopic first ionization energies (Be 9.3227, B 8.2980, N 14.5341, O 13.6181 eV) | `kramida_nist_asd_2024` | NIST ASD v5.12 Ionization Energies database (`10.18434/T4W30F`) |
| Atomic electron affinities and F vs Cl reversal (3.40119 vs 3.61273 eV) | `andersen_1999` | `J. Phys. Chem. Ref. Data` 28(6), pp. 1511–1533 |
| Pauling thermochemical and Allen spectroscopic electronegativity scales | `pauling_1932`, `allen_1989` | `J. Am. Chem. Soc.` 54(9), pp. 3570–3582; `J. Am. Chem. Soc.` 111(25), pp. 9003–9014 |
| Transition-metal d-orbital collapse and contractions | `schwarz_2010`, `cordero_2008` | `J. Chem. Educ.` 87(4), pp. 444–448; `Dalton Trans.` (21), p. 2832 |

## 2. Research Methodology

IUPAC periodicity nomenclature, NIST ASD v5.12 spectroscopic ionization energies, JPCRD atomic negative-ion reference data, and crystallographic radii compilations were cross-referenced on 2026-12-17. Explanations contrast idealized one-electron screening models directly against experimental quantum anomalies in both English and Indonesian.

## 3. Verification Performed and Unexecuted Checks

- **Executed in research sandbox (2026-12-17):** Core Schema 1.1.0 validation via `Draft202012Validator` (0 errors); exact eV-to-kJ/mol unit conversion check (1 eV = 96.485 332 123 kJ mol⁻¹); prototype verification of `slater_zeff_outermost`, `periodic_position_iupac`, and `allen_electronegativity` across normal, boundary, and invalid cases (3/3 invalid checks raised `ValueError`).
- **Unexecuted:** Repository `validator.py` CLI check and packaged `test_cases.json` execution in CI.

## 4. Remaining Uncertainties and Known Limitations

- **Group 3 Debate:** IUPAC has not finalized a single binding resolution between Sc–Y–La–Ac and Sc–Y–Lu–Lr for Group 3; `periodic_position_iupac` flags f-block rows explicitly (`group: None`).
- **Model Limits:** Slater's screening model is bounded to Z ≤ 36 and does not replicate s–p splitting or electron-pairing anomalies.

## 5. AI Assistance Disclosure and Pending Human Review

Drafted with AI multidisciplinary research assistance under Mission 07 instructions. Independent qualified human scientific review (L3/L4) and formal license clearance remain deferred and are not claimed.
