#1. Basic return
#Returns a single value from a function.
'''
def add(a, b):
    return a + b

result = add(3, 5)
print(result)   # Output: 8

#2. Returning Multiple Values
#Python returns multiple values as a tuple.
def calculate(a, b):
    return a + b, a - b, a * b

sum_val, diff, prod = calculate(10, 5)
print(sum_val, diff, prod)   # Output: 15 5 50

'''

'''
#3. return Without Value
#Returns None.
def greet(name):
    print("Hello", name)
    return

print(greet("Vijay"))   

'''
#4. Early return
#Stops function execution early.

def check_positive(num):
    if num <= 0:
        return "Not Positive"
    return "Positive"

print(check_positive(5))   # Output: Positive
print(check_positive(-2))  # Output: Not Positive


#5. return Inside Loop
#Exits the function when condition is met.
def find_number(nums, target):
    for n in nums:
        if n == target:
            return "Found"
    return "Not Found"

print(find_number([1, 3, 5, 7], 5))   # Found


#6. Returning Boolean
#Common in validation functions.

def is_even(num):
    return num % 2 == 0

print(is_even(4))   # True
print(is_even(7))   # False


#7. Returning a List
#Function processes and returns a collection.

def squares(n):
    return [i * i for i in range(n)]

print(squares(5))   # [0, 1, 4, 9, 16]


#8. Returning a Dictionary
#Useful for structured data

def get_student():
    return {
        "name": "Vijay",
        "course": "Python",
        "level": "Beginner"
    }

print(get_student())

#9. return vs print
#Important difference

def demo():
    return 10

def demo_print():
    print(10)
    return None

print(demo())        # 10
print(demo_print())  # None

