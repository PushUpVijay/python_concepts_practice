#1. pass in an if statement
x = 10

if x > 5:
    pass  # placeholder, does nothing
else:
    print("x is 5 or less")

print("Program continues")


#2. pass in a loop
#Useful when you want to ignore a condition for now.

for i in range(5):
    if i == 3:
        pass
    else:
        print(i)


#3. pass in a function
#Function is declared but not implemented yet.
#Allows the program to run without errors.
def future_function():
    pass


#4. pass in a class
#Class structure defined without implementation.
class MyClass:
    pass
#This is commonly used during design or planning.


#5. pass in exception handling
try:
    x = int("abc")
except ValueError:
    pass

print("Error ignored, program continues")
#6. pass vs continue
#Key difference example:
for i in range(3):
    if i == 1:
        pass
    print(i)

for i in range(3):
    if i == 1:
        continue
    print(i)
    
#7. Why pass exists?
#Python requires an indented block, even if it’s empty.

# if True:

if True:
    pass


'''
✅ Summary
pass is a null statement
Used as a placeholder
Keeps code syntactically valid
Common in if, loops, functions, classes, try-except
'''
