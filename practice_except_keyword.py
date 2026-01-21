'''
# Catching a Specific Exception (Best Practice)
try:
    x = int("abc")
except ValueError:
    print("Conversion failed")

'''

'''
#Multiple except Blocks
try:
    a = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError:
    print("Invalid value")
'''
'''
#except with Exception Object

try:
    x = int("abc")
except ValueError as e:
    print("Error:", e)
'''


'''
#try–except–else
#else runs only if no exception occurs.
try:
    x = int("10")
except ValueError:
    print("Error occurred")
else:
    print("Conversion successful:", x)
'''

'''
#try–except–finally
#finally runs always, whether an exception occurs or not.

try:
    file = open("data.txt")
except FileNotFoundError:
    print("File not found")
finally:
    print("Execution completed")
'''

'''
#7. Catching Multiple Exceptions Together
try:
    x = int("abc")
except (ValueError, TypeError):
    print("Type or value error occurred")
'''


'''
#8. Nested try–except

#Used when different parts need separate error handling.

try:
    try:
        x = int("abc")
    except ValueError:
        print("Inner error handled")
except:
    print("Outer error handled")
'''
'''
#9. Custom Exception Handling
#Raising and catching your own exception
try:
    age = -5
    if age < 0:
        raise ValueError("Age cannot be negative")
except ValueError as e:
    print(e)
'''

#10. Real-World Example (User Input)
#Very common in applications.

'''
try:
    num = int(input("Enter a number: "))
    print(10 / num)
except ZeroDivisionError:
    print("Number cannot be zero")
except ValueError:
    print("Please enter a valid number")
'''