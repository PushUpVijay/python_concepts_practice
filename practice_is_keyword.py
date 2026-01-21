#Basic is Example
#In Python, is is a keyword used to check object identity, not value equality.
# It checks whether two variables refer to the same object in memory.

a = 10
b = 10

print(a is b)      # True
print(a == b)      # True

#Small integers are cached in Python, so both point to the same object.

#2.is vs == (Important Difference)
x = [1, 2, 3]
y = [1, 2, 3]

print(x == y)   # True  (same values)
print(x is y)   # False (different objects)


#3.Checking None (Best Practice)
value = None

if value is None:
    print("Value is None")


#4.is not Example
a = "python"
b = "java"

print(a is not b)  # True


#5.Mutable Objects Example
list1 = []
list2 = list1

print(list1 is list2)   # True


#6.Immutable Objects Example
a = 500
b = 500

print(a == b)   # True
print(a is b)   # False (usually, depends on implementation)

c = 12345678901234567890
d = 12345678901234567890

print(c is d)

#7.Function Return Identity
def create_list():
    return []

l1 = create_list()
l2 = create_list()

print(l1 is l2)  # False


#8.Boolean Example

x = True
y = True

print(x is y)  # True



'''
| Operator | Purpose               |
| -------- | --------------------- |
| `is`     | Same object in memory |
| `==`     | Same value            |
| `is not` | Different objects     |

'''