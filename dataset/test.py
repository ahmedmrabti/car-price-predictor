from random import randint
import  numpy as np
p=(np.random.randint(1, 10))   # gives you, say, 7
np.random.randint(1, 10)   # gives you 3
np.random.randint(1, 10)   # gives you 9
np.random.seed(42)
print(p)
print("--------------------------")
print(np.random.randint(1, 100))
print(np.random.randint(1, 100))
print(np.random.randint(1, 16, 500))
