#1.Raising a Built-in Exception
#Use case: Input validation
'''
age = -5

if age < 0:
    raise ValueError("Age cannot be negative")
'''
#2.Raising Exception Inside a Function
#Prevents invalid operations
def withdraw(balance, amount):
    if amount > balance:
        raise ValueError("Insufficient balance")
    return balance - amount

print(withdraw(500, 700))

