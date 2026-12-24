# Data Careers with Python, lesson 26: Hypothesis tests: t-test, p-values, chi-square and the two kinds of error
# Example 1, try this change: Plot both groups.
# Learn it step by step on https://learningquiz.in

import numpy as np
import pandas as pd
from scipy import stats

rng = np.random.default_rng(42)
a = rng.normal(100, 15, 80)    # control
b = rng.normal(108, 15, 80)    # variant

t, p = stats.ttest_ind(a, b, equal_var=False)   # Welch's t-test
print(f"Welch t={t:.2f}, p={p:.4f}")
print("one-sample p vs 100:", round(stats.ttest_1samp(b, popmean=100).pvalue, 4))
print("Mann-Whitney p:", round(stats.mannwhitneyu(a, b).pvalue, 4))

# Chi-square test of independence on a 2x2 table of counts
table = pd.DataFrame({"clicked": [48, 30], "not_clicked": [152, 170]},
                     index=["design_A", "design_B"])
chi2, p_chi, dof, expected = stats.chi2_contingency(table)
print(f"chi2={chi2:.2f}, p={p_chi:.4f}, dof={dof}")
import matplotlib.pyplot as plt
plt.boxplot([a, b])
plt.xticks([1, 2], ["control", "variant"])
plt.title("Control vs variant"); plt.show()
