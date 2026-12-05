import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("cars.csv")

plt.figure(figsize=(10, 6))

plt.hist(df["price"], bins=20, edgecolor="black")

plt.title("Price Distribution")
plt.xlabel("Price")
plt.ylabel("Number of Products")

plt.show()