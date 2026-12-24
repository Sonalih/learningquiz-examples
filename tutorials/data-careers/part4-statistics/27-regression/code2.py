# Data Careers with Python, lesson 27: Linear regression with statsmodels: coefficients, R-squared and residuals
# Code sample 2 from the lesson.
# Learn it step by step on https://learningquiz.in

import numpy as np
import pandas as pd
import statsmodels.api as sm

rng = np.random.default_rng(3)
df = pd.DataFrame({"years_exp": rng.uniform(0, 10, 120)})
df["salary"] = 40_000 + 3_500 * df["years_exp"] + rng.normal(0, 5_000, 120)
model = sm.OLS(df["salary"], sm.add_constant(df[["years_exp"]])).fit()

new = pd.DataFrame({"const": [1.0], "years_exp": [5.0]})
fr = model.get_prediction(new).summary_frame(alpha=0.05)
print("predicted salary at 5 years:", round(fr["mean"].iloc[0]))
print("95% CI for the AVERAGE at 5 years:", round(fr["mean_ci_lower"].iloc[0]), "to", round(fr["mean_ci_upper"].iloc[0]))
print("95% PI for ONE person at 5 years :", round(fr["obs_ci_lower"].iloc[0]), "to", round(fr["obs_ci_upper"].iloc[0]))
