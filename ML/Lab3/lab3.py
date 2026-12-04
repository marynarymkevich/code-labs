from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import confusion_matrix
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import recall_score
from sklearn.neural_network import MLPRegressor
from sklearn.linear_model import LinearRegression
from sklearn.compose import TransformedTargetRegressor

DATA = Path(__file__).parent
digits = load_digits() 
churn = pd.read_csv(DATA / "churn.csv")


# Exercise 1
print("Shape:", digits.data.shape)
print("First 10:", digits.target[:10])

# plt.imshow(digits.images[0], cmap="Greys")
# plt.title(f"Target: {digits.target[0]}")
# plt.show()


# Exercise 2
X_train, X_test, y_train, y_test = train_test_split(
    digits.data, digits.target, test_size=0.2, random_state=42, stratify=digits.target
)

log_reg = LogisticRegression(max_iter=5000)
log_reg.fit(X_train, y_train)

print("LR accuracy:", round(log_reg.score(X_test, y_test), 3))


# Exercise 3
X_train_scaled = X_train / 16
X_test_scaled = X_test / 16

mlp = MLPClassifier(hidden_layer_sizes=(50,), max_iter=1000, random_state=42)
mlp.fit(X_train_scaled, y_train)

print("MLP accuracy:", round(mlp.score(X_test_scaled, y_test), 3))


# Exercise 4
y_pred = mlp.predict(X_test_scaled)
cm = confusion_matrix(y_test, y_pred)
print("Confusion Matrix:\n", cm)
# The model mainly mixes up 1 and 8 and once 0 with 4 and 6 with 8.


# Exercise 5
sizes = [(5,), (20,), (100,), (100, 50)]

for size in sizes:
    model = MLPClassifier(hidden_layer_sizes=size, max_iter=1000, random_state=42)
    model.fit(X_train_scaled, y_train)
    acc = model.score(X_test_scaled, y_test)
    print(f"Size {size} accuracy: {round(acc, 3)}")

# Does bigger always mean better? No, bigger does not always mean better. After 20 accuracy is around 0.981


# Exercise 6
plt.plot(mlp.loss_curve_)
plt.xlabel("epoch")
plt.ylabel("loss")
plt.title("Training Loss Curve")
plt.show()

print("Number of epochs trained:", mlp.n_iter_)

# The loss drops rapidly during the first 50 epochs and then gradually flattens out near 0.
# Training stops automatically around 353 epochs when the loss stops improving


# Exercise 7
wrong_indices = (y_pred != y_test).nonzero()[0]
first_wrong = wrong_indices[0]

print("Real digit:", y_test[first_wrong])
print("Network guess:", y_pred[first_wrong])

plt.imshow(X_test[first_wrong].reshape(8, 8), cmap="Greys")
plt.show()

# Would you have guessed right? Probably not, it looks like 8


# Exercise 8
X_churn = churn.drop(columns=["customer_id", "churned"])
y_churn = churn["churned"]

X_train_c, X_test_c, y_train_c, y_test_c = train_test_split(
    X_churn, y_churn, test_size=0.2, random_state=42, stratify=y_churn
)

mlp_no_scale = MLPClassifier(hidden_layer_sizes=(20,), max_iter=1000, random_state=42)
mlp_no_scale.fit(X_train_c, y_train_c)
pred_no_scale = mlp_no_scale.predict(X_test_c)

print("Without scaling accuracy:", round(mlp_no_scale.score(X_test_c, y_test_c), 3))
print("Without scaling recall:", round(recall_score(y_test_c, pred_no_scale), 3))

mlp_scaled = make_pipeline(
    StandardScaler(),
    MLPClassifier(hidden_layer_sizes=(20,), max_iter=1000, random_state=42)
)
mlp_scaled.fit(X_train_c, y_train_c)
pred_scaled = mlp_scaled.predict(X_test_c)

print("With scaling accuracy:", round(mlp_scaled.score(X_test_c, y_test_c), 3))
print("With scaling recall:", round(recall_score(y_test_c, pred_scaled), 3))

# Accuracy stays 0.85 both times, but recall doubles from 0.121 to 0.242 after scaling.


# Exercise 9
# Should we use a neural network to predict churn, or the logistic regression from earlier?
# We should use logistic regression because:
# 1. It works better and faster on small tables like our churn data (1000 rows).
# 2. It is much easier to explain which factors cause churn (e.g. support tickets or days since last order).


# Exercise 10
apartments = pd.read_csv(DATA / "apartments.csv")
apartments = pd.get_dummies(apartments, drop_first=True)

X_apt = apartments.drop(columns=["price_kr"])
y_apt = apartments["price_kr"]

X_train_a, X_test_a, y_train_a, y_test_a = train_test_split(
    X_apt, y_apt, test_size=0.2, random_state=42
)

mlp_apt = TransformedTargetRegressor(
    regressor=make_pipeline(
        StandardScaler(),
        MLPRegressor(hidden_layer_sizes=(50, 50), max_iter=5000, random_state=42)
    ),
    transformer=StandardScaler()
)
mlp_apt.fit(X_train_a, y_train_a)
print("MLPRegressor R2:", round(mlp_apt.score(X_test_a, y_test_a), 3))

lr_apt = LinearRegression()
lr_apt.fit(X_train_a, y_train_a)
print("LinearRegression R2:", round(lr_apt.score(X_test_a, y_test_a), 3))

# Simple LinearRegression (R2 = 0.932) wins MLPRegressor (R2 = 0.913) on this small dataset.