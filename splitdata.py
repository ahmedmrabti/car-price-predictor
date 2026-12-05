from sklearn.model_selection import train_test_split
import pandas as pd
 

df =pd.read_csv("dataset/cars.csv")
x=df[["age","km"]]
y=df["price"]
x_train, x_test, y_train, y_test = train_test_split(
    x, y,
    test_size=0.2,
    random_state=42
)
print ("x_train", x_train.shape)
print("Test size :", x_test.shape)