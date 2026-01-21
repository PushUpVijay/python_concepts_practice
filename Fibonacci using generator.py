def fib(limit):
    a, b = 0, 1
    while a <= limit:
        yield a
        
        a, b = b, a + b
        
        
values=fib(5)
for num in values:
    print(num)