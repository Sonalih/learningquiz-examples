# Data Careers with Python, lesson 27: Linear regression with statsmodels: coefficients, R-squared and residuals
# Code sample 4 from the lesson.
# Learn it step by step on https://learningquiz.in

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

rng = np.random.default_rng(8)
n = 200
df = pd.DataFrame({"years": rng.uniform(0, 10, n), "team": rng.choice(["data", "web", "ops"], n)})
bump = df["team"].map({"data": 6_000, "web": 0, "ops": -4_000})
df["salary"] = 45_000 + 3_000 * df["years"] + bump + rng.normal(0, 5_000, n)

m = smf.ols("salary ~ years + C(team)", data=df).fit()
print(m.params.round(0))
