"""Custom feature engineering. Used INSIDE the sklearn Pipeline (never fit outside it)."""
import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin

PAY_COLS = ["PAY_0", "PAY_2", "PAY_3", "PAY_4", "PAY_5", "PAY_6"]
BILL_COLS = [f"BILL_AMT{i}" for i in range(1, 7)]
PAYAMT_COLS = [f"PAY_AMT{i}" for i in range(1, 7)]


class CreditFeatureEngineer(BaseEstimator, TransformerMixin):
    """Adds utilization, payment ratio, delinquency counts and bill trend."""

    def fit(self, X, y=None):
        return self

    def transform(self, X):
        X = X.copy()
        limit = X["LIMIT_BAL"].replace(0, np.nan)
        X["UTIL_LATEST"] = X["BILL_AMT1"] / limit
        X["UTIL_MEAN"] = X[BILL_COLS].mean(axis=1) / limit
        bill_sum = X[BILL_COLS].clip(lower=0).sum(axis=1).replace(0, np.nan)
        X["PAY_RATIO"] = (X[PAYAMT_COLS].sum(axis=1) / bill_sum).fillna(0).clip(0, 5)
        X["MONTHS_DELINQUENT"] = (X[PAY_COLS] >= 1).sum(axis=1)
        X["MAX_DELAY"] = X[PAY_COLS].max(axis=1)
        X["BILL_TREND"] = (X["BILL_AMT1"] - X["BILL_AMT6"]) / limit
        for c in ["EDUCATION", "MARRIAGE"]:  # collapse undocumented codes
            valid = {"EDUCATION": [1, 2, 3], "MARRIAGE": [1, 2]}[c]
            X[c] = X[c].where(X[c].isin(valid), other=0)
        return X
