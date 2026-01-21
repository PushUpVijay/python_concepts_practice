#1.Basic logical OR
a = 5
b = 10

print(a > 3 or b < 5)   # True (first condition is True)

#2.Both conditions False
x = 2
y = 4

print(x > 5 or y > 10)   # False

#3. Using or in an if statement
age = 17

if age < 18 or age > 60:
    print("Discount applicable")

#4.or with strings

name = ""

result = name or "Guest"
print(result)   # Guest

#example:
a=-1
res= a or 1
print(res)  #1

#5.or with numbers
a = 0
b = 100

print(a or b)   # 100


#6.Short-circuit behavior
def check():
    print("Function called")
    return True

print(True or check())   # check() is NOT called

#7.Multiple conditions
marks = 45

if marks < 35 or marks > 90:
    print("Special case")

#8.Input validation example
username = None

if username == "" or username is None:
    print("Invalid username")
