from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier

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

probs = clf.predict_proba(Xc_test.head(5))
preds = clf.predict(Xc_test.head(5))

for i in range(len(preds)):
    print(f"Customer {i}: proba={probs[i].round(3)}, pred={preds[i]}")

# Two numbers in each row are the probability of staying and the probability of leaving



# Exercise 9

tree = DecisionTreeClassifier(max_depth=3, random_state=42)
tree.fit(Xc_train, yc_train)

print("Logistic regression accuracy:", clf.score(Xc_test, yc_test))
print("Decision tree accuracy:", tree.score(Xc_test, yc_test))

# Both models get almost the same accuracy



# Exercise 10

print(export_text(tree, feature_names=list(Xc.columns)))

# The first question is days_since_last_order <= 185.5



# Exercise 11

cluster_cols = ["orders_last_year", "avg_order_value"]
scaler = StandardScaler()
X_scaled = scaler.fit_transform(churn[cluster_cols])

kmeans = KMeans(n_clusters=3, n_init=10, random_state=42)
churn["cluster"] = kmeans.fit_predict(X_scaled)

print(churn["cluster"].value_counts())
print(churn.groupby("cluster")[["orders_last_year", "avg_order_value", "churned"]].mean())

# Cluster 0: 527, lowest orders 5.633776, moderate order value 456.333966, highest churn 0.210626
# Cluster 1: 291, highest orders 11.079038, moderate order value 460.463918, lowest churn 0.096220
# Cluster 2: 182, moderate orders 7.763736, big order value 960.219780, moderate churn 0.148352



# Exercise 12

for k in [1, 5, 15]:
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(Xc_train, yc_train)
    print(f"k={k}: {knn.score(Xc_test, yc_test)}")

# k=5 and k=15 are best - 0.83 vs 0.745 for k=1