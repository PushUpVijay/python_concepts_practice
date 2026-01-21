#1. Basic for loop with a list
fruits = ["apple", "banana", "cherry"]

for fruit in fruits:
    print(fruit)
    
    
#2. for loop with range()
for i in range(5):
    print(i)


#3. for loop with start, stop, step
for i in range(1, 10, 2):
    print(i)

#4. Loop through a string
for ch in "Python":
    print(ch)

#5. for loop with if condition
numbers = [1, 2, 3, 4, 5]

for num in numbers:
    if num % 2 == 0:
        print(num, "is even")

#for with else
for i in range(3):
    print(i)
else:
    print("Loop finished")

#7. Nested for loop
for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)

#8. for with break
for i in range(5):
    if i == 3:
        break
    print(i)
#for with continue
for i in range(5):
    if i == 3:
        continue
    print(i)
#10. Looping with enumerate()
colors = ["red", "green", "blue"]

for index, color in enumerate(colors):
    print(index, color)

#11. Looping through a dictionary
student = {"name": "Vijay", "age": 25, "course": "Python"}

for key, value in student.items():
    print(key, ":", value)

#12. List comprehension (compact for)

squares = [x*x for x in range(5)]
print(squares)


#Key Takeaway

#for is used to iterate over sequences (list, tuple, string, dict, range)
#It is not condition-based like while
#Very common in data processing, ML, automation, and backend work