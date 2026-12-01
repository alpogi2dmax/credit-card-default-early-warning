# Data usage guide
- **Source:** UCI Machine Learning Repository, "Default of Credit Card Clients" (dataset id 350).
  https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients
- **Citation:** Yeh, I. C., & Lien, C. H. (2009). The comparisons of data mining techniques for the
  predictive accuracy of probability of default of credit card clients. Expert Systems with Applications, 36(2), 2473-2480.
- **Expected shape:** 30,000 rows x 25 columns (ID + 23 features + target). Default rate 22.12%.
- **Target:** `default.payment.next.month` (1 = default).
- Place the file at `data/raw/credit_default_raw.csv` (verify shape and default rate after download).
- Confirm the license on the UCI page before redistributing the raw file.
