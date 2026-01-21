names = ["Anna", "Bob", "Charlie", "Diana"]
presentation_names = iter(names)
print(next(presentation_names))  # Anna
print(next(presentation_names))  # Bob  
print(next(presentation_names))  # Charlie
print(next(presentation_names))  # Diana
print(next(presentation_names))  # This will raise StopIteration