# Data Careers with Python, lesson 25: Sampling, standard error, the central limit theorem and confidence intervals
# Code sample 2 from the lesson.
# Learn it step by step on https://learningquiz.in

import numpy as np

rng = np.random.default_rng(9)
N = 200_000
score = rng.normal(6.0, 2.0, N).clip(0, 10)           # true satisfaction, 0 to 10
print("true average satisfaction :", round(score.mean(), 2))

# Happy customers are more likely to answer an optional pop-up survey
reply_chance = 1 / (1 + np.exp(-(score - 6)))
answered = rng.random(N) < reply_chance
print("pop-up survey replies     :", int(answered.sum()), " average", round(score[answered].mean(), 2))

pick = rng.choice(N, size=400, replace=False)          # a small random sample
print("random sample of 400      :", len(pick), "      average", round(score[pick].mean(), 2))
