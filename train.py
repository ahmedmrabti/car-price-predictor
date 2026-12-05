from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
import pandas as pd
import joblib
 

df =pd.read_csv("dataset/cars.csv")
x=df[["age","km"]]
y=df["price"]
x_train, x_test, y_train, y_test = train_test_split(
    x, y,
    test_size=0.2,
    random_state=42
)
model = LinearRegression()
model.fit(x_train, y_train)      # ← THE LEARNING HAPPENS HERE

print("Trained!")
print("Intercept (b):", model.intercept_)
print("Coefficients (a₁, a₂):", model.coef_)




y_pred = model.predict(x_test)           

mae = mean_absolute_error(y_test, y_pred)
r2  = r2_score(y_test, y_pred)

print(f"MAE: ${mae:.0f}  (average error in dollars)")
print(f"R² : {r2:.3f}    (1.0 = perfect, 0 = useless)")
joblib.dump(model, "car_model.pkl")