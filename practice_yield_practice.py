#1.Basic yield Example
'''
def my_generator():
    yield 1
    yield 2
    yield 3

for value in my_generator():
    print(value)
#yield returns a value one at a time and remembers state.

#2.yield vs return
def using_return():
    return 1
    return 2   # never executed

def using_yield():
    yield 1
    yield 2

print(using_return())
print(list(using_yield()))
#print(list(using_return()))

#return stops function execution
# yield pauses and resumes

#3.Generator for Numbers (Range-like)
def count_up_to(n):
    for i in range(1, n + 1):
        yield i
    

for num in count_up_to(5):
    print(num)

count_up_to(5)

#4.Using next() with yield
def letters():
    yield 'A'
    yield 'B'
    yield 'C'

gen = letters()
print(next(gen))
print(next(gen))
print(next(gen))


#5.Yield in a Loop

def even_numbers(limit):
    for i in range(limit):
        if i % 2 == 0:
            yield i

print(list(even_numbers(10)))


#6. Generator Expression (Shortcut)

squares = (x * x for x in range(5))
print(list(squares))

#Same idea as yield, but shorter syntax.

#7. Infinite Generator (Careful ⚠️)

def infinite_numbers():
    num = 1
    while True:
        yield num
        num += 1

gen = infinite_numbers()
print(next(gen))
print(next(gen))
print(next(gen))
'''
#8. yield for Memory Efficiency
def read_large_data():
    for i in range(1000000):
        yield i

# Processes values one by one, not all at once
for val in read_large_data():
    pass

#yield from Example
def sub_gen():
    yield 1
    yield 2

def main_gen():
    yield from sub_gen()
    yield 3

print(list(main_gen()))

#When to Use yield

# Large data
# Streaming data
# Infinite sequences
# Performance & memory optimization