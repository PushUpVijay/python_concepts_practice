#Example 1: Basic nonlocal usage
def outer():
    x = 10

    def inner():
        nonlocal x
        x = x + 5
        print("Inner x:", x)

    inner()
    print("Outer x:", x)

outer()
'''
#Example 2: Without nonlocal (Error case)
def outer():
    x = 10

    def inner():
        x = x + 5   # ❌ Error
        print(x)

    inner()

outer()
'''


#Example 3: Counter using nonlocal
def counter():
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment

c = counter()
print(c())
print(c())
print(c())

#Real-world use
#✔ Closures
#✔ Maintaining state
#✔ Function factories


#Example 4: Multiple inner calls modifying outer variable
def calculator():
    total = 0

    def add(x):
        nonlocal total
        total += x
        return total

    def subtract(x):
        nonlocal total
        total -= x
        return total

    return add, subtract

add, sub = calculator()
print(add(10))
print(add(5))
print(sub(3))

#Example 5: nonlocal vs global
x = 100

def outer():
    x = 10

    def inner():
        nonlocal x
        x += 1
        print("Inner x:", x)

    inner()
    print("Outer x:", x)

outer()
print("Global x:", x)

'''
Difference Between nonlocal and global

| Keyword    | Affects                    |
| ---------- | -------------------------- |
| `nonlocal` | Nearest enclosing function |
| `global`   | Module-level variable      |

When to use nonlocal

✔ Nested functions
✔ Closures
✔ State preservation without classes

❌ Cannot be used at global scope
❌ Variable must exist in outer function



'''