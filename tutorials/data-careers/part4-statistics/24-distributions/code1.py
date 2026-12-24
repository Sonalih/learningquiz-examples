# Data Careers with Python, lesson 24: Probability and distributions with SciPy: normal, binomial and z-scores
# Code sample 1 from the lesson.
# Learn it step by step on https://learningquiz.in

from scipy import stats

# Support tickets arrive at an average of 4 per hour
tickets = stats.poisson(mu=4)
print("P(exactly 0 in an hour):", round(tickets.pmf(0), 4))
print("P(exactly 4 in an hour):", round(tickets.pmf(4), 4))
print("P(10 or more in an hour):", round(tickets.sf(9), 4))
print("mean and variance:", tickets.mean(), tickets.var())

# The wait between tickets is exponential with mean 1/4 hour = 15 minutes
wait = stats.expon(scale=15)
print("P(wait longer than 30 min):", round(wait.sf(30), 4))
print("median wait (min):", round(wait.median(), 2))
