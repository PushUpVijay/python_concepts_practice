#1. Basic if Statement
age = 18

if age >= 18:
    print("You are eligible to vote")


#2.if with else
number = 5

if number % 2 == 0:
    print("Even number")
else:
    print("Odd number")

#3. if – elif – else

marks = 78
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")


#4. Nested if
age = 20
has_id = True

if age >= 18:
    if has_id:
        print("Entry allowed")
    else:
        print("ID required")

#5. if with Logical Operators
username = "admin"
password = "1234"

if username == "admin" and password == "1234":
    print("Login successful")


#6. if with in Operator
fruits = ["apple", "banana", "mango"]

if "banana" in fruits:
    print("Banana is available")

#7. if with Comparison Operators
x = 10
y = 20

if x != y:
    print("x and y are not equal")

#8. One-Line if (Ternary Expression)
age = 16
result = "Adult" if age >= 18 else "Minor"
print(result)

#9. if with Boolean Value
is_active = True
if is_active:
    print("Account is active")

#10. if inside a Loop
numbers = [1, 2, 3, 4, 5]

for n in numbers:
    if n % 2 == 0:
        print(n, "is even")

#Key Points to Remember ✅
#if checks a condition
#Indentation is mandatory
#Conditions must evaluate to True or False
#Often used with else, elif, loops, and functions