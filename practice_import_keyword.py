#1.Basic import

import math

print(math.sqrt(16))
print(math.pi)


#2.Import multiple modules
import math, random

print(math.factorial(5))
print(random.randint(1, 10))

#3.Import with alias (as)
#Used to shorten module names (very common in practice).
import numpy as np
import pandas as pd

arr = np.array([1, 2, 3])
df = pd.DataFrame({"A": [1, 2, 3]})
#print(arr)
print(df)


#4.Import specific items (from ... import ...)
#Import only what you need.
from math import sqrt, pow

print(sqrt(25))
print(pow(2, 3))

#5.Import everything (*) ❌ (Not recommended)

from math import *

print(sqrt(36))
print(pi)

#6.Import with alias from module
from math import factorial as fact

print(fact(5))

#7.Import a user-defined module
import calculator

print(calculator.add(3, 4))

#7.Conditional import
#Useful when a module is optional.

try:
    import matplotlib.pyplot as plt
except ImportError:
    print("Matplotlib not installed")


