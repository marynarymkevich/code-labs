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

# print(df.head(5))
# print(df.shape)



# Exercise 3

print(df.describe())
# Cheapest - 4.500000e+05
# Most expensive - 5.460000e+06
# Average - 3.061000e+06



# Exercise 4

