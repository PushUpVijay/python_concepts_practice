numbers = [10, 20, 30]

# get iterator
it = iter(numbers)

print(next(it))  # 10
print(next(it))  # 20
print(next(it))  # 30
# next(it)  # This will raise StopIteration
