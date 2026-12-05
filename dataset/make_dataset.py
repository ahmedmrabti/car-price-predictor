import numpy as np
import pandas as pd
np.random.seed(42)
n=500
age=np.random.randint(1,16,n)
km=age*(np.random.randint(10000, 20000, n))+np.random.randint(0, 20000, n)
price=30000-(age*1500)-(km*0.05)+np.random.randint(0, 2000, n)
price=np.maximum(price,2000)
price=np.round(price,2)
df = pd.DataFrame({"age": age, "km": km, "price": price})
df.to_csv("cars.csv", index=False)