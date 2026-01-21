class InfiniteCounter:
    def __init__(self):
        self.num = 0

    def __iter__(self):
        return self

    def __next__(self):
        self.num += 1
        return self.num

it = InfiniteCounter()

print(next(it))  # 1
print(next(it))  # 2
print(next(it))  # 3
