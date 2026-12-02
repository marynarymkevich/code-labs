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
# c) Unsupervised
# d) Supervised — Regression
# e) Supervised — Classification
# f) Unsupervised



# Exercise 7

plt.figure(figsize=(8, 5))
plt.scatter(df["area_m2"], df["price_kr"], alpha=0.6)
plt.xlabel("Area (m²)")
plt.ylabel("Price (kr)")
plt.title("Apartment Price vs. Area")
plt.show()
# What pattern do you see? Larger apartments generally cost more, but there is some spread/variance because other factors
# (district, distance to center, or condition) also affect price.



# Exercise 8

from sklearn.linear_model import LinearRegression

X = df[["area_m2"]]
y = df["price_kr"]

model = LinearRegression()
model.fit(X, y)

print("coef_:", model.coef_)
print("intercept_:", model.intercept_)

# What does the coefficient mean in kronor?
# Each additional m² adds about 38000 kr to the predicted apartment price.
# intercept_ (about 494000 kr) is where the straight line starts on the price axis.



# Exercise 9

pred_70 = model.predict(pd.DataFrame({"area_m2": [70]}))
print("Predicted price for 70 m2:", pred_70[0])
# Predicted price for 70 m2: 3166354.936894791



# Exercise 10

new_areas = pd.DataFrame({"area_m2": [30, 70, 120]})
predictions = model.predict(new_areas)

for area, price in zip(new_areas["area_m2"], predictions):
    print(f"{area} m2 -> {price:.2f} kr")

diff_120_70 = predictions[2] - predictions[1]
print("Difference (120 vs 70 m2):", diff_120_70)
print("50 * coef_:", 50 * model.coef_[0])

# Yes, the differences match the coefficient, a straight line has constant slope,
# so each extra m² adds coef_ about 38172 kr, and +50 m² adds about 1908604 kr



# Exercise 11

X2 = df[["area_m2", "distance_center_km"]]
model_2f = LinearRegression()
model_2f.fit(X2, y)

apartments_2f = pd.DataFrame({
    "area_m2": [70, 70],
    "distance_center_km": [1, 8],
})
preds_2f = model_2f.predict(apartments_2f)

print("1 km from center:", round(preds_2f[0]))
print("8 km from center:", round(preds_2f[1]))
print("Difference:", round(preds_2f[0] - preds_2f[1]))

# About 3503000 kr vs 2714000 kr -> ~789000 kr cheaper at 8 km from the center