#The del keyword in Python is used to delete objects, variables, list elements, dictionary keys, or slices.
'''
#Delete a variable
a=10
print(a)
del a
print(a)


'''

'''
#Delete an element from a list (by index)

numbers = [10, 20, 30, 40]
del numbers[1]
print(numbers)

'''

'''
#Delete multiple elements using slicing
nums = [1, 2, 3, 4, 5, 6]
del nums[0:1]
print(nums)



#Delete multiple elements using slicing
nums = [1, 2, 3, 4, 5, 6]
del nums[0:2]
print(nums)

#Delete multiple elements using slicing
nums = [1, 2, 3, 4, 5, 6]
del nums[0:3]
print(nums)


nums = [1, 2, 3, 4, 5, 6]
del nums[0:4]
print(nums)



nums = [1, 2, 3, 4, 5, 6]
del nums[0:5]
print(nums)


nums = [1, 2, 3, 4, 5, 6]
del nums[0:6]
print(nums)
'''
'''
nums = [1, 2, 3, 4, 5, 6]
del nums[1:0]
print(nums)



nums = [1, 2, 3, 4, 5, 6]
del nums[1:1]
print(nums)


nums = [1, 2, 3, 4, 5, 6]
del nums[1:2]
print(nums)

nums = [1, 2, 3, 4, 5, 6]
del nums[1:3]
print(nums)

nums = [1, 2, 3, 4, 5, 6]
del nums[1:4]
print(nums)


nums = [1, 2, 3, 4, 5, 6]
del nums[1:5]
print(nums)

nums = [1, 2, 3, 4, 5, 6]
del nums[1:6]
print(nums)

'''
# Slicing Concept url https://chatgpt.com/c/6964a52e-d31c-8321-8f57-93af612ba2a3

'''
#Delete only 4 number from the list
nums = [1, 2, 3, 4, 5, 6]
del nums[3:4]
print(nums)
'''

'''

#Delete elements from 2nd index to the end
# deleting 2nd index element
nums = [1, 2, 3, 4, 5, 6]
del nums[2:3]
print(nums)

#deleting 2nd, 3rd index elements
nums = [1, 2, 3, 4, 5, 6]
del nums[2:4]
print(nums)

#deleting 2nd, 3rd, 4th index elements
nums = [1, 2, 3, 4, 5, 6]
del nums[2:5]
print(nums)

#deleting 2nd, 3rd, 4th, 5th index elements
nums = [1, 2, 3, 4, 5, 6]
del nums[2:6]
print(nums)
'''

'''
#Deleting elements from 3rd index to the end
#Deleting only 4th index element
nums = [1, 2, 3, 4, 5, 6]
del nums[3:4]
print(nums)

#Deleting elements from 3th and 4th index
nums = [1, 2, 3, 4, 5, 6]
del nums[3:5]
print(nums)

#Deleting elements from 3th to 5th index
nums = [1, 2, 3, 4, 5, 6]
del nums[3:6]
print(nums)
'''
'''
#Delete elements from list from 4th index to the end
#Deleting only 4th element
nums = [1, 2, 3, 4, 5, 6]
del nums[4:5]
print(nums)

#Deleting only 4th and 5th index
nums = [1, 2, 3, 4, 5, 6]
del nums[4:6]
print(nums)


'''

'''
#Delete elements from list from 5th index to the end
#Deleting only 5th element
nums = [1, 2, 3, 4, 5, 6]
del nums[5:6]
print(nums)

nums = [1, 2, 3, 4, 5, 6]
del nums[5:7]
print(nums)

nums = [1, 2, 3, 4, 5, 6]
del nums[6:6]
print(nums)

'''

'''
#Delete entire list
data = [100, 200]
del data
print(data)   # ❌ NameError
'''

'''
#Delete a key from a dictionary
dic_data = {'a': 100, 'b': 200, 'c': 300}
del dic_data['b']
print(dic_data)
'''

'''
#Delete an object attribute
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    
person = Person("Alice", 30)
del person.age
print(hasattr(person, 'age'))  # Output: False
'''

'''
text = "Python"
del text[0]
#TypeError: 'str' object doesn't support item deletion
'''

'''
text = "Python"
print(text[1:])
print(text[2:6])
'''


'''
#Delete items in nested structures
dic_nested = {'numbers': [10, 20, 30, 40], 'letters': ['a', 'b', 'c']}
del dic_nested['numbers'][2]
print(dic_nested)
'''
