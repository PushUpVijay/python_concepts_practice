
"""
#Basic continue example
for i in range(1, 6):
    if i == 3:
        continue
    print(i)

#Skip even numbers, Print only odd numbers.
for i in range(1,11):
    if i % 2 == 0:
        continue
    print(i)


# continue in a while loop
i=0
while i<10:
    i += 1
    if i == 5:
        continue
    print(i)

#Important: In while loops, update the counter before continue to avoid infinite loops.
#Skip specific values in a list
fruits = ["apple", "banana", "cherry", "date"]
for fruit in fruits:
    if fruit.startswith("b"):
        continue
    print(fruit)

#Skip invalid data (real-world example)
numbers = [1,-27,78,-8,96]
for num in numbers:
    if num < 0:
        continue
    print(num)

#continue with nested loops
for i in range(1,4):
    for j in range(1,4):
        if j == 2:
            continue
        print(f"i={i}, j={j}")
"""
#Key difference: continue vs break
'''

| Keyword    | Behavior                  |
| ---------- | ------------------------- |
| `continue` | Skips current iteration   |
| `break`    | Exits the loop completely |


continue = skip and move forward
break = stop the loop

'''
