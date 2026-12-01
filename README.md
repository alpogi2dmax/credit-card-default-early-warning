# Credit Card Default Early-Warning

## BLUF (Bottom Line Up Front)
_Fill in at MVP and final: what we built, headline result in business terms (e.g., "the model captures X% of
defaults in the top 20% of accounts contacted, cutting estimated losses by Y% versus the current rule"),
and the one recommendation for executives._

## Business problem
A card issuer's collections team can only contact a limited number of customers each month. We rank
accounts by the probability of defaulting next month so outreach goes to the highest-risk accounts first.
**Stakeholders:** Credit Risk, Collections, Finance, Customer Experience, Compliance.

## Data
UCI "Default of Credit Card Clients" (30,000 accounts, Taiwan, Apr-Sep 2005). See `data/README.md`.

## Approach (CRISP-DM)
1. Business understanding  2. Data understanding (EDA)  3. Data preparation (sklearn Pipeline)
4. Modeling (logistic regression, random forest, gradient boosting; stratified CV; tuned)
5. Evaluation (PR-AUC primary; recall at threshold; cost-weighted threshold; fairness check)
6. Deployment (pickled pipeline + dashboard)

## Results
_Table of baseline-to-final model metrics, key plots._

## Dashboard
_Link here (also linked inside the notebook)._

## Repo structure
```
data/        raw/ and processed/ data, plus data usage guide
notebooks/   main analysis notebook(s)
models/      pickled sklearn Pipeline
images/      saved figures for README and slides
src/         reusable code (feature engineering transformer)
```

## How to reproduce
```
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
# put the dataset in data/raw/ (see data/README.md), then run notebooks/ top to bottom
```

## Limitations and next steps
_Single snapshot (no time-based validation), 2005 Taiwan data, sensitive attributes (sex, age, marital status)._
