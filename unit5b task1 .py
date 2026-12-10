
# Parent class
class Animal:
    def eat(self):
        print("Animal is eating")

# Child class
class Dog(Animal):
    def bark(self):
        print("Dog is barking")

# Creating object
d = Dog()

# Accessing parent and child methods
d.eat()
d.bark()
