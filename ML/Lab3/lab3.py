from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import confusion_matrix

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