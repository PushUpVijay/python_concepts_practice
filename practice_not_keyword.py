#1.Basic Boolean Negation
is_logged_in = False

print(not is_logged_in)

#2.Using not in if Condition
age = 15

if not age >= 18:
    print("Minor")

#3.not with Comparison Operators
#Negates a comparison result.
a = 10
b = 20

print(not a > b)


#4.not with in Keyword
fruits = ["apple", "banana", "mango"]

if "orange" not in fruits:
    print("Orange is not available")

#5.not with Functions Returning Boolean
# Useful when functions return True or False.
def is_even(num):
    return num % 2 == 0

if not is_even(7):
    print("Odd number")
    
#6.not with Empty Data Structures
data = [1]

if not data:
    print("List is empty")

