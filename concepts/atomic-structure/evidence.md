# Evidence and Provenance — Atomic Structure

- **Concept ID:** `chemistry.fundamentals.atomic-structure`
- **Version:** `0.1.0`
- **Validation Level:** `L0` (Preliminary Research Draft)
- **License Status:** `NOASSERTION` (Formal rights clearance deferred)

## 1. Scientific Claim-to-Source Mapping

| Scientific Claim / Quantity | Primary Reference Key(s) | Exact Locator |
| :--- | :--- | :--- |
| Definitions of atomic number (Z), mass number (A), nuclide, isotope, ion, atomic mass, relative atomic mass | `iupac_goldbook_2025` | Gold Book v5.0.0: `A00499`, `M03726`, `N04257`, `I03331`, `I03158`, `A00496`, `R05258` |
| Proton, neutron, electron rest masses, elementary charge e, m_u, R_inf, a_0 | `mohr_codata_2025` | CODATA 2022 tables (`J. Phys. Chem. Ref. Data` 54, 033105; NIST SP 961; NIST `allascii.txt`) |
| Nuclide atomic masses and nuclear mass defect relative to carbon-12 | `wang_ame2020_2021` | Table I and Sec. 1 (`Chin. Phys. C` 45, 030003) |
| Abundance-weighted A_r(E, P), standard atomic weights A_r°(E), interval notation [a, b] | `prohaska_ciaaw_2022`, `ciaaw_table_2024` | Equations (1)–(2), pp. 573–580; CIAAW 2024 Table |
| Nuclear atom inference from alpha-particle scattering | `rutherford_1911` | `Phil. Mag.` 21(125), pp. 669–688 |
| Hydrogenic energy quantization E_n = -Z^2 R_inf h c / n^2 | `bohr_1913` | `Phil. Mag.` 26(151), pp. 1–25 |
| Pauli exclusion principle and closed-shell capacity 2n^2 | `pauli_1925` | `Z. Phys.` 31, pp. 765–783 |
| Wave-mechanical atomic orbital formulation | `schrodinger_1926` | `Ann. Phys.` 384, pp. 361–376 |
| Transition-metal d-orbital collapse and (n+l) exceptions (Cr, Cu, cation ionization) | `schwarz_2010` | `J. Chem. Educ.` 87(4), pp. 444–448, Eqs. (2)–(8) |
| Introductory curriculum framing and bilingual scope alignment | `openstax_chem2e_2019` | Chapters 2 (Sec. 2.1–2.3) and 6 (Sec. 6.2–6.4) |

## 2. Research Methodology

Primary metrology standards (IUPAC Gold Book v5.0.0, CIAAW 2021/2024 reports, NIST CODATA 2022) and foundational physics/chemistry papers were directly retrieved and verified on 2026-12-17. Explanations were independently synthesized in canonical English and translated into natural Bahasa Indonesia with identical equations, assumptions, and fictional worked examples.

## 3. Verification Performed and Unexecuted Checks

- **Executed in research sandbox (2026-12-17):**
  1. `concept.json` passed `jsonschema.Draft202012Validator` against verbatim candidate Core Schema 1.1.0 (0 errors).
  2. `R_inf * h * c / e = 13.605693122990514 eV` and `m_p / m_e` were cross-checked with 50-digit `Decimal` arithmetic.
  3. Prototype `examples.py` functions matched exact `Fraction` analytical targets (0.00e+00 discrepancy for fictional Elements Q and E) and rejected all invalid inputs tested (6/6).
- **Unexecuted:** Repository-level `AZWORXSCIENCE/core` `validator.py` CLI check and standalone CI execution of `test_cases.json` against extracted `examples.py`.

## 4. Remaining Uncertainties and Known Limitations

- **Model Limitations:** `aufbau_electron_configuration` implements idealized Madelung (n+l) filling only and does not replicate transition-metal or f-block experimental ground states; Bohr energy omits finite nuclear mass, relativistic, and QED corrections.
- **Provenance Uncertainty:** OpenStax 2019 print/PDF front matter lists CC BY 4.0 whereas 2026 web pages display CC BY-NC-SA with AI-use notices; no OpenStax text or figures were reproduced.

## 5. AI Assistance Disclosure and Pending Human Review

This L0 concept package was drafted with AI multidisciplinary research assistance under AZWORXSCIENCE Mission 07 instructions. Independent qualified human scientific review (L3/L4) and formal rights/licensing verification remain strictly pending and are not claimed.
