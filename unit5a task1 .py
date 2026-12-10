
class Student:
    # Attributes
    name = "Divya"
    age = 15

    # Method
    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

# Creating an object
s1 = Student()

# Accessing attributes
print("Student Name:", s1.name)
print("Student Age:", s1.age)

# Accessing method
s1.display()
