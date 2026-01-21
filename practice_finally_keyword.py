#In Python, the finally keyword is used with try–except blocks.
#The code inside finally always executes, whether an exception occurs or not.
#It’s commonly used for cleanup tasks (closing files, releasing resources, etc.).

'''

#1. Basic try–except–finally
try:
    x = 10 / 2
except ZeroDivisionError:
    print("Cannot divide by zero")
finally:
    print("Execution completed")

'''

'''
#2.finally with an exception
try:
    x = 10 / 0
except ZeroDivisionError:
    print("Division by zero error")
finally:
    print("This block always executes")
'''

'''
#3. finally without except
try:
    print("Inside try block")
finally:
    print("Inside finally block")
'''

'''
#Closing a file using finally
file = None
try:
    file = open("data.txt", "r")
    print(file.read())
except FileNotFoundError:
    print("File not found")
finally:
    if file:
        file.close()
        print("File closed")
'''

'''
#finally with multiple except blocks

try:
    num = int("abc")
except ValueError:
    print("Value error occurred")
except TypeError:
    print("Type error occurred")
finally:
    print("Conversion attempt finished")
'''


'''
#finally executes even with return
def test():
    try:
        return 10
    finally:
        print("Finally block executed")

print(test())
'''

#Real-world use cases of finally
#Closing files
#Closing database connections
#Releasing locks
#Cleaning temporary resources

'''
Key Points

finally always executes

Used mainly for cleanup

Executes even if:

Exception occurs

No exception occurs

return is used


'''