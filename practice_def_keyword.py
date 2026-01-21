
'''
#Basic function (no parameters)
def greet():
    print("Hello, Welcome to Python!")

greet()
'''

'''
#Function with parameters
def greet(name):
    print(f"Hello, {name}! Welcome to Python!") 
    
greet("Alice")
'''

'''
def add(a, b):
    return a + b

result = add(10, 5)
print(result)
'''
'''
#Function with default parameters
def greet(name="Guest"):
    print(f"Hello, {name}! Welcome to Python!") 

#greet()
greet("Bob")
'''

'''
def calculate(a,b):
    return a+b, a-b, a*b, a/b

sum_,sub,mul,div = calculate(20, 5)

print("Division:", div)
print("substraction", sub)
print("Multiplication:", mul)
print("Addition:", sum_)


'''
#Function with keyword arguments
'''
def student_info(name, age):
    print(name, age)

student_info(age=25, name="Vijay")


'''

#Function using *args (variable arguments)
'''
def add_numbers(*numbers):
    total = 0
    for num in numbers:
        total += num
    return total

print(add_numbers(1, 2, 3, 4))

'''

#Function using **kwargs (keyword arguments)
'''
def employee_details(**info):
    for key, value in info.items():
        print(key, ":", value)

employee_details(name="Vijay", role="Developer", salary=60000)


'''
#Recursive function

'''
def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))
'''

'''
#Nested function
def outer():
    def inner():
        print("Inside inner function")
    inner()

outer()
'''
