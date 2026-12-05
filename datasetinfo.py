import pandas as pd
 

df =pd.read_csv("dataset/cars.csv")
print(df.head())
print("shape",df.shape)
x=df[["age","km"]]
y=df["price"]
print(x.shape)
print(y.shape)



