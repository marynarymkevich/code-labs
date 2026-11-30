from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import sklearn

DATA = Path(__file__).parent # the folder this .py file is in
df = pd.read_csv(DATA / "apartments.csv")


# Exercise 1

# print(sklearn.__version__)
# print(pd.__version__)



# Exercise 2

print(df.head(5))
print(df.shape)



# Exercise 3

print(df.describe())
# Cheapest - 4.500000e+05
# Most expensive - 5.460000e+06
# Average - 3.061000e+06



# Exercise 4

avg_price_by_district = (
    df.groupby("district")["price_kr"].mean().sort_values(ascending=False)
)
print(avg_price_by_district)
# Centrum the highest average price - 3.409885e+06



# Exercise 5
 
# Label (y) - price_kr
# Features (X) — area_m2, distance_center_km, rooms (but others can be used as well)
# This is regression, because price_kr is a continuous numerical value rather than a category/class.



# Exercise 6

# a) Supervised — Regression
# b) Supervised - Classification
# c) Unsupervised — Classification
# d) Supervised — Regression
# e) Supervised — Classification
# f) Unsupervised  — Classification



# Exercise 7

plt.figure(figsize=(8, 5))
plt.scatter(df["area_m2"], df["price_kr"], alpha=0.6)
plt.xlabel("Area (m²)")
plt.ylabel("Price (kr)")
plt.title("Apartment Price vs. Area")
plt.show()
# What pattern do you see? Larger apartments generally cost more, but there is some spread/variance because other factors
# (district, distance to center, or condition) also affect price.