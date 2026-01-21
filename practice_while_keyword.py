#1.Basic while Loop
count = 1

while count <= 5:
    print(count)
    count += 1
#2.while Loop with User Input
#Repeats until the correct value is entered.
password = ""

while password != "python":
    password = input("Enter password: ")

print("Access granted")


#3.Infinite while Loop
#Runs forever unless explicitly stopped.
'''
while True:
    print("Running...")
'''
#4.while with break
#Stops the loop when a condition is met.

num = 1

while num <= 10:
    if num == 6:
        break
    print(num)
    num += 1

#5.while with continue
#Skips the current iteration.

num = 0

while num < 5:
    num += 1
    if num == 3:
        continue
    print(num)

#6.while with else
#else executes when the loop ends normally (not by break).
num = 1

while num <= 3:
    print(num)
    num += 1
else:
    print("Loop finished")

#7.Countdown Timer Example
#Real-world usage.

count = 5

while count > 0:
    print("Countdown:", count)
    count -= 1

print("Blast off 🚀")


#8.Validate Input Using while
#Keeps asking until valid input is given.
age = -1

while age < 0:
    age = int(input("Enter your age: "))

print("Your age is", age)

#Key Points About while
#✔ Used when number of iterations is unknown
#✔ Condition must eventually become False
#✔ Risk of infinite loop if condition never changes
