import joblib
import pandas as pd

model = joblib.load("car_model.pkl")   # ← loads from disk, no training
l=round(model.predict(pd.DataFrame({"age": [5], "km": [80000]}))[0])
print(l)