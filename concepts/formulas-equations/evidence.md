# Evidence and Provenance — Chemical Formulas and Symbolic Equations

- **Concept ID:** `chemistry.fundamentals.formulas-equations`
- **Version:** `0.1.0`
- **Validation Level:** `L0` (Preliminary Research Draft)
- **License Status:** `NOASSERTION`

## 1. Scientific Claim-to-Source Mapping

| Scientific Claim / Quantity | Primary Reference Key(s) | Exact Locator |
| :--- | :--- | :--- |
| Empirical, molecular, and structural formula definitions, enclosing marks, element ordering | `connelly_redbook_2005` | Chapter IR-4: Sec. IR-4.2, IR-4.2.3, IR-4.3, IR-4.4 |
| Formal definitions of empirical formula and molecular formula | `iupac_goldbook_2025` | Gold Book v5.0.0: `E02063`, `M03987` |
| Molar mass additivity and quantity calculus conventions | `brett_greenbook_2023` | 4th Ed. Abridged (2023), molar mass M_B definition |
| Matrix null-space formulation of equation balancing, rank-nullity, underdetermined systems | `thorne_2010` | `Chem. Educator` 15, pp. 304–308 |
| Pedagogical misconceptions on subscripts vs. coefficients | `openstax_chem2e_2019` | Chapters 2.4, 3.2, 4.1 |

## 2. Research Methodology

IUPAC inorganic formula conventions (Red Book Chapter IR-4), Gold Book terminology, Green Book quantity definitions, and Thorne's matrix null-space balancing analysis were verified on 2026-12-17. All worked and computational examples were constructed using benign fictional symbols exclusively to uphold Mission 07 safety boundaries.

## 3. Verification Performed and Unexecuted Checks

- **Executed in research sandbox (2026-12-17):** Core Schema 1.1.0 `Draft202012Validator` (0 errors); exact rational Gauss-Jordan prototype checks on 3 benign fictional equations (`X2 + Y2 -> XY3`, `A2B3 + C -> A + CB2`, `P3Q8 + R2 -> PR2 + Q2R`), empirical/molecular formula resolution, and rejection of unbalanceable and underdetermined systems (4/4 invalid checks raised `ValueError`).
- **Unexecuted:** Repository `validator.py` CLI check and CI execution of `test_cases.json`.

## 4. Remaining Uncertainties and Known Limitations

The rational null-space balancer handles neutral symbolic compositions only and omits explicit electric-charge rows for ionic half-reactions, nuclear transmutations, and non-stoichiometric berthollide phases.

## 5. AI Assistance Disclosure and Pending Human Review

Drafted with AI multidisciplinary research assistance under Mission 07 instructions. Independent qualified human scientific review (L3/L4) and formal license clearance remain deferred and are not claimed.
