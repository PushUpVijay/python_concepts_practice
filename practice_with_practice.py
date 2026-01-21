#1. with keyword – File handling (most common example)
#Without with
file = open("data.txt", "r")
content = file.read()
file.close()



#With with (recommended)
with open("data.txt", "r") as file:
    content = file.read()

print(content)


#2. Writing to a file using with

with open("output.txt", "w") as file:
    file.write("Hello Python")


#3. with keyword – Multiple resources
with open("data.txt") as f1, open("data.txt") as f2:
    print(f1.read())
    print(f2.read())



#4. with keyword – Using try-like safety
#Even if an error occurs, with ensures cleanup.
with open("data.txt", "r") as file:
    print(file.read())
# file is closed automatically here








#5. with keyword – Using a lock (threading example)
import threading

lock = threading.Lock()

with lock:
    print("Critical section")



#6. Custom class using with keyword
class MyContext:
    def __enter__(self):
        print("Entering context")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Exiting context")

with MyContext():
    print("Inside the with block")




#Key Points to Remember 🔑
#with simplifies resource management
#Automatically handles setup and cleanup
#Commonly used with files, locks, database connections
#Uses special methods: __enter__() and __exit__()