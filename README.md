# Seller Sentry

Seller Sentry classifies an online shop as likely fraudulent or legitimate and explains each verdict in plain English.

## Status
| Step | Status |
|------|--------|
| Problem statement | Done |
| Repo setup | In progress |
| Data inspection | Not started |
| Baseline model | Not started |
| XGBoost + SHAP + ablation | Not started |
| Streamlit checker | Not started |
| Fresh-URL test | Not started |

## Dataset
Fraudulent and Legitimate Online Shops Dataset, Mendeley Data.
DOI: 10.17632/m7xtkx7g5m.1. Licence: CC BY 4.0.
1,140 shops (579 fraudulent, 561 legitimate), 26 fields.

## Known limitations
- Fraudulent and legitimate shops may come from different sources, which can bias results.
- Some fields use special codes (-1, "hidden").
- The data is from 2023 and may be out of date.
- The classes are artificially balanced, unlike the real world.

## Legacy
`legacy/` holds an earlier rule-based Amazon scraper prototype, kept for reference.

See PROBLEM.md for the project definition.

Training data is mainly from European sources. Performance on Indian e-shops is evaluated separately and may differ.