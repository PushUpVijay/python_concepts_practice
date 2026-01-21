'''
#Basic if-elif-else Example
num = 0

if num > 0:
    print("Positive number")
elif num < 0:
    print("Negative number")
else:
    print("Zero")


'''

'''
#Multiple elif Conditions
marks = 78

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Fail")
'''
'''
#elif with Strings
day = "Sunday"

if day == "Monday":
    print("Work day")
elif day == "Saturday":
    print("Weekend")
elif day == "Sunday":
    print("Holiday")
else:
    print("Invalid day")

'''

'''
#Using elif in User Input Example

age = int(input("Enter your age: "))
if age < 18:
    print("Minor")
elif age >= 18 and age < 60:
    print("Adult")
else:
    print("Senior Citizen")
'''


#elif vs Multiple if
#Wrong (checks all conditions unnecessarily):
'''
x=0
if x > 0:
    print("Positive")
if x < 0:
    print("Negative")
'''

'''
#Correct using elif
x=0
if x > 0:
    print("Positive")
elif x < 0:
    print("Negative")
else:
    print("Zero")
'''

'''
#elif Inside a Loop
for i in range(-1, 2):
    if i > 0:
        print(i, "is positive")
    elif i < 0:
        print(i, "is negative")
    else:
        print(i, "is zero")
'''

'''
Key Rules of elif

✔ elif must come after if
✔ You can have multiple elif statements
✔ else is optional
✔ Only one block runs

'''