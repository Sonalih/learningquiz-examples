# Data Careers with Python, lesson 27: Linear regression with statsmodels: coefficients, R-squared and residuals
# Example 1, try this change: Much noisier salaries.
# Learn it step by step on https://learningquiz.in

import numpy as np
import pandas as pd
import statsmodels.api as sm

rng = np.random.default_rng(3)
df = pd.DataFrame({"years_exp": rng.uniform(0, 10, 120)})
df["salary"] = 40_000 + 3_500 * df["years_exp"] + rng.normal(0, 20_000, 120)

X = sm.add_constant(df[["years_exp"]])      # adds the intercept column
model = sm.OLS(df["salary"], X).fit()

print(model.params.round(1))                 # const, years_exp
print(model.pvalues.round(4))
print("R-squared:", round(model.rsquared, 3))
print(model.conf_int().round(0))
resid = model.resid
print("mean residual:", round(resid.mean(), 6), " residual sd:", round(resid.std(), 0))
# print(model.summary())  # full table
