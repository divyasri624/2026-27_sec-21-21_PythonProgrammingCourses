
# Parent class 1
class Father:
    def show_father(self):
        print("Father class")

# Parent class 2
class Mother:
    def show_mother(self):
        print("Mother class")

# Child class
class Child(Father, Mother):
    def show_child(self):
        print("Child class")

# Creating object
c = Child()

c.show_father()
c.show_mother()
c.show_child()
