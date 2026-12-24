# Data Careers with Python, lesson 26: Hypothesis tests: t-test, p-values, chi-square and the two kinds of error
# Code sample 4 from the lesson.
# Learn it step by step on https://learningquiz.in

import numpy as np
from scipy import stats

rng = np.random.default_rng(14)
before = rng.normal(60, 10, 25)
after = before + rng.normal(2, 4, 25)               # the same 25 people measured twice
print("paired t-test       p =", round(stats.ttest_rel(before, after).pvalue, 4))
print("independent (wrong) p =", round(stats.ttest_ind(before, after).pvalue, 4))

g1, g2, g3 = rng.normal(50, 8, 30), rng.normal(51, 8, 30), rng.normal(55, 8, 30)
print("one-way ANOVA (3 groups) p =", round(stats.f_oneway(g1, g2, g3).pvalue, 4))
print("Kruskal-Wallis (ranks)   p =", round(stats.kruskal(g1, g2, g3).pvalue, 4))

print("Fisher exact (small 2x2) p =", round(stats.fisher_exact([[8, 2], [3, 7]])[1], 4))
table = [[48, 152], [30, 170]]
print("chi-square 2x2, default correction p =", round(stats.chi2_contingency(table)[1], 4))
print("chi-square 2x2, correction=False  p =", round(stats.chi2_contingency(table, correction=False)[1], 4))
