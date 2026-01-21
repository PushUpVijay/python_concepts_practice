#1. Simple lambda function
add = lambda a, b: a + b
print(add(3, 5))


#2. Lambda without assigning to a variable
print((lambda x: x * x)(4))

#Common Use Cases
#3.Lambda with map()
numbers = [1, 2, 3, 4]
squares = list(map(lambda x: x * x, numbers))
print(squares)

#4. Lambda with filter()
numbers = [1, 2, 3, 4, 5, 6]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)


#5. Lambda with sorted()
students = [("John", 85), ("Alice", 92), ("Bob", 78)]
sorted_students = sorted(students, key=lambda x: x[1])
print(sorted_students)

#print(type(students))

#Lambda vs Normal Function

#Normal function
def multiply(a, b):
    return a * b

print(multiply(1,2))

#Lambda function
multiply = lambda a, b: a * b
print(multiply(1,2))

#Key Points to Remember
#Lambda functions are short and simple
#Best for one-time use
#Cannot contain multiple statements
#Improves readability in functional-style code