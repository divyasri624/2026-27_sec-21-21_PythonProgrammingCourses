
class Student:
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    # Getter method
    def get_age(self):
        return self.__age

    # Setter method
    def set_age(self, age):
        self.__age = age

# Creating object
s1 = Student("Divya", 15)

# Using getter
print("Age:", s1.get_age())

# Using setter
s1.set_age(16)

# Display updated age
print("Updated Age:", s1.get_age())
