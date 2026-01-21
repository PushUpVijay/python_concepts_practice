#1.Basic try–except
#Handles runtime errors without crashing the program.
try:
    x = int("10a")
    print(x)
except ValueError:
    print("Conversion failed")
    
#2.Handling Multiple Exceptions
#Different errors handled separately.
try:
    a = int(input("Enter number: "))
    b = 10 / a
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError:
    print("Invalid input")


#3 try with else
#else runs only if no exception occurs.

try:
    num = int("20")
except ValueError:
    print("Error occurred")
else:
    print("Conversion successful:", num)

#4.try with finally
#finally always executes, used for cleanup.

try:
    file = open("data.txt", "r")
    print(file.read())
except FileNotFoundError:
    print("File not found")
finally:
    print("Closing file (if opened)")

#5.Complete try-except-else-finally
#All blocks together.
try:
    a = int(input("Enter a number: "))
    result = 100 / a
except ZeroDivisionError:
    print("Zero division error")
except ValueError:
    print("Invalid number")
else:
    print("Result:", result)
finally:
    print("Execution completed")

#6.Catching Multiple Exceptions Together
#Using a tuple.
try:
    x = int("abc")
except (ValueError, TypeError):
    print("Either ValueError or TypeError occurred")

#7.Catching All Exceptions (Not Recommended)
#Use only for debugging.
try:
    risky_operation()
except Exception as e:
    print("Error:", e)
#Avoid in production unless necessary.


#8.Nested try Blocks
#One try inside another.
try:
    try:
        x = int("xyz")
    except ValueError:
        print("Inner error")
except Exception:
    print("Outer error")

#9.try with raise
#Manually raise an exception.
try:
    age = -5
    if age < 0:
        raise ValueError("Age cannot be negative")
except ValueError as e:
    print(e)
