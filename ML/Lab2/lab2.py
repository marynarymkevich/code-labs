from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, LogisticRegression

DATA = Path(__file__).parent
apartments = pd.read_csv(DATA / "apartments.csv")
churn = pd.read_csv(DATA / "churn.csv")



# Exercise 1

y = apartments["price_kr"]
X = pd.get_dummies(apartments.drop(columns=["price_kr"]), dtype=int)
print(X.columns)



# Exercise 2

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
print("Train rows:", len(X_train), "Test rows:", len(X_test))



# Exercise 3

model = LinearRegression()
model.fit(X_train, y_train)
print("Test R2:", model.score(X_test, y_test))



# Exercise 4

coefs = pd.Series(model.coef_, index=X.columns)
print(coefs)

# Balcony add about 146376 kr
# Every extra km from the centre changes price by about -108987 kr
# rooms is negative (-59924 kr) because area_m2 is fixed and more rooms means smaller rooms



# Exercise 5

new_apartment = pd.DataFrame([{
    "area_m2": 65,
    "rooms": 3,
    "floor": 2,
    "year_built": 1995,
    "distance_center_km": 1.8,
    "balcony": 1,
    "monthly_fee_kr": 3500,
    "district_Centrum": 0,
    "district_Eriksberg": 0,
    "district_Gottsunda": 0,
    "district_Luthagen": 1,
    "district_Sävja": 0,
}])
new_apartment = new_apartment[X.columns]

predicted_price = model.predict(new_apartment)[0]
print("Predicted price:", round(predicted_price))



# Exercise 6

print(churn["churned"].value_counts())



# Exercise 7

Xc = churn.drop(columns=["customer_id", "churned"])
yc = churn["churned"]

Xc_train, Xc_test, yc_train, yc_test = train_test_split(
    Xc, yc, test_size=0.2, random_state=42, stratify=yc
)

clf = LogisticRegression(max_iter=1000)
clf.fit(Xc_train, yc_train)
print("Test accuracy:", clf.score(Xc_test, yc_test))



# Exercise 8

# probs = clf.predict_proba(Xc_test)
