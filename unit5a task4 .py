
class Student:
    def __init__(self):
        self.name = "Divya"       # Public attribute
        self._age = 15            # Protected attribute
        self.__marks = 90         # Private attribute

    def display(self):
        print("Name:", self.name)
        print("Age:", self._age)
        print("Marks:", self.__marks)

# Creating object
s1 = Student()

# Accessing attributes
print("Name:", s1.name)
print("Age:", s1._age)

# Accessing private attribute through method
s1.display()
