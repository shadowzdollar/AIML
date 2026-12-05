
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from sklearn.linear_model import LinearRegression

# Downloading and preparing the data

data_root = "https://github.com/ageron/data/raw/main/"

lifesat = pd.read_csv(data_root + "lifesat/lifesat.csv")

X = lifesat[["GDP per capita (USD)"]].values
y = lifesat[["Life satisfaction"]].values

# Plotting and visualization

lifesat.plot(
    kind="scatter",
    grid=True,
    x="GDP per capita (USD)",
    y="Life satisfaction"
)

plt.axis([23_500, 62_500, 4, 9])
plt.show()

# Defining the model

model = LinearRegression()

# Training the model

model.fit(X, y)

# Making the prediction for Cyprus

X_new = [[37_655.2]]

print(model.predict(X_new))

