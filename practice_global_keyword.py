#python global keyword examples

#1.Basic Example – Modifying a Global Variable
x = 10  # global variable

def update():
    global x
    x = 20

update()
print(x)

#2.Without global (Common Mistake)
x = 10

def update():
    x = 20   # local variable

update()
print(x)

#3.Access Global Variable (No global Needed)
#global is required only when modifying, not when reading.
x = 5

def show():
    print(x)

show()

#4.Global Variable with Calculation
count = 0

def increment():
    global count
    count += 1

increment()
increment()
print(count)

#5.Using Global in Multiple Functions
total = 100

def add():
    global total
    total += 50

def subtract():
    global total
    total -= 30

add()
subtract()
print(total)

#6.Global Variable Defined Inside Function
def create():
    global msg
    msg = "Hello Python"

create()
print(msg)

#7.Global vs Local with Same Name

value = 10

def test():
    global value
    value = 50
    print("Inside:", value)

test()
print("Outside:", value)



#When NOT to Use global
#Avoid global when:
#Writing large applications
#Working with multi-threading
#Better alternatives exist (function parameters, return values, classes)

#Better Alternative Example
def increment(count):
    return count + 1

count = 0
count = increment(count)
print(count)
