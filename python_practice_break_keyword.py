#example python program, take 1 to 100 numbers and print numbers which are not divisble by 9
"""
i = 1
while i<=100:
    
    if i%9 == 0:
        break
    
    print(i)
    i = i+1

#break when searching for an item
numbers = [10, 20, 30, 40, 50]

for num in numbers:
    if num == 30:
        print("Found 30")
        break

#break in nested loops
for i in range(3):
    for j in range(3):
        if j == 1:
            break
        print(i, j)

#Using break with user input
while True:
    user_input = input("Enter 'q' to quit: ")
    if user_input == 'q':
        break
    print("You entered:", user_input)
"""