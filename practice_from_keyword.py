#Basic from ... import example
from math import sqrt
print(sqrt(16))

#Import multiple items
from math import sqrt, pow

print(sqrt(25))
print(pow(2, 3))


#Import everything (*) – Not recommended
from math import *

print(sin(0))
print(pi)


#Using from with alias (as)
from math import factorial as fact

print(fact(5))


#Import from your own Python file (module)
from calculator import add, subtract

print(add(10, 5))
print(subtract(120,39))


#Import class using from

from datetime import date

today = date.today()
print(today)

#Import specific exception class
from builtins import ValueError

try:
    int("abc")
except ValueError:
    print("Conversion failed")

#Import constants
from math import pi

print(pi * 2)
#from with packages (folder structure)

#Assuming calculator.py is inside a folder named 'packages'
from packages.calculate import mul, div  
print(mul(10, 5)) 
print(div(10, 5))

#📌 When to use from
#✔ When you need specific functions/classes
#✔ When names are clear and unique
#❌ Avoid in large projects if it causes confusion


