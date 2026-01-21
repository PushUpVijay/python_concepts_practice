from abc import ABC, abstractmethod

# Abstract Class
class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass  # abstract method (no implementation)

# Child class must implement sound()
class Dog(Animal):
    def sound(self):
        return "Bark"

class Cat(Animal):
    def sound(self):
        return "Meow"

# Using the classes
d = Dog()
c = Cat()

print(d.sound())  # Bark
print(c.sound())  # Meow
