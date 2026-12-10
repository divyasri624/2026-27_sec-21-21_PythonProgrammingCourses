
class Student:
    school = "ABC School"

    # Instance method
    def display(self):
        print("Name:", self.name)

    # Class method
    @classmethod
    def show_school(cls):
        print("School:", cls.school)

    # Static method
    @staticmethod
    def message():
        print("Welcome to Python Programming")

# Creating object
s1 = Student()
s1.name = "Divya"

# Calling methods
s1.display()
Student.show_school()
Student.message()
