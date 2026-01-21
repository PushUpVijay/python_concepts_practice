#1.Check membership in a list

fruits = ["apple", "banana", "cherry"]

print("apple" in fruits)     # True
print("mango" in fruits)     # False

#Checks whether an element exists in a collection.

#2.Check membership in a tuple
numbers = (1, 2, 3, 4)

print(3 in numbers)   # True
print(5 in numbers)   # False


#3.Check membership in a set (very fast)
colors = {"red", "green", "blue"}

print("green" in colors)   # True

#4.Check keys in a dictionary
student = {"name": "Vijay", "age": 25}

print("name" in student)    # True (checks keys)
print("Vijay" in student)   # False
print("age" in student)     # True


#5.Check values in a dictionary
print("Vijay" in student.values())  # True


#6.Use in with strings

text = "Python is powerful"

print("Python" in text)   # True
print("java" in text)     # False


#7.Use in in a for loop
for ch in "Python":
    print(ch)

#8.Use in with if condition
allowed_users = ["admin", "manager"]

user = "admin"

if user in allowed_users:
    print("Access granted")


#9. Use not in
blocked_users = ["guest"]

if "admin" not in blocked_users:
    print("User is allowed")

#Key points to remember
#in checks membership
#Works with list, tuple, set, string, dictionary
#For dictionaries, it checks keys by default
#not in is the opposite of in