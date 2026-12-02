# Seller Sentry: Problem Statement

**Task:** Seller Sentry classifies an online shop as likely fraudulent or legitimate and explains each verdict in plain English.

**User:** A shopper checking a shop before buying.

**Primary metric:** F1 on the fraud class, reported with recall, precision and a confusion matrix.

**Split:** Stratified train/test split, switching to a grouped split if duplicate domains are found.

**Non-goals:** Not a legal judgement, not a live blocklist.

**Definition of done:** Baseline model and XGBoost, SHAP explanations, ablation study, a working Streamlit checker, and a test on 30+ fresh URLs.