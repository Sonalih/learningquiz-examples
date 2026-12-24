# Data Careers with Python, lesson 23: Descriptive statistics: mean, median, spread and outliers
# Code sample 3 from the lesson.
# Learn it step by step on https://learningquiz.in

import pandas as pd

shops = pd.DataFrame({
    "shop":   ["North"] * 6 + ["South"] * 2,
    "rating": [4.0, 4.5, 4.0, 5.0, 4.5, 4.0, 2.0, 3.0],
})
per_shop = shops.groupby("shop")["rating"].mean()
print(per_shop.round(2))
print("mean of the shop means:", round(per_shop.mean(), 2))
print("mean of all ratings   :", round(shops["rating"].mean(), 2))
