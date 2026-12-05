import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("cars.csv")

plt.scatter(df["km"], df["price"])

plt.title("carsssssss")
plt.xlabel("km")
plt.ylabel("price")

plt.show()