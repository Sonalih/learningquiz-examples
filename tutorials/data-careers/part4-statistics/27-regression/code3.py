# Data Careers with Python, lesson 27: Linear regression with statsmodels: coefficients, R-squared and residuals
# Code sample 3 from the lesson.
# Learn it step by step on https://learningquiz.in

import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.stats.outliers_influence import variance_inflation_factor

rng = np.random.default_rng(4)
n = 150
temp_c = rng.normal(20, 5, n)                          # temperature in Celsius
temp_f = temp_c * 9 / 5 + 32 + rng.normal(0, 0.3, n)   # nearly the same column in Fahrenheit
sales = 100 + 4 * temp_c + rng.normal(0, 15, n)

X = sm.add_constant(pd.DataFrame({"temp_c": temp_c, "temp_f": temp_f}))
m = sm.OLS(sales, X).fit()
print(m.params.round(2).to_dict())
print("standard errors:", m.bse.round(2).to_dict())
print("VIF:", [round(float(variance_inflation_factor(X.values, i)), 1) for i in (1, 2)])

print("same model on three random halves of the rows:")
for seed in (1, 2, 3):
    idx = np.random.default_rng(seed).choice(n, n // 2, replace=False)
    h = sm.OLS(sales[idx], X.iloc[idx]).fit()
    print(f"  temp_c={h.params['temp_c']:7.2f}  temp_f={h.params['temp_f']:7.2f}  prediction at 20C/68F: {h.predict([[1, 20, 68]])[0]:.1f}")
