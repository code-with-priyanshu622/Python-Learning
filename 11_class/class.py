# ============================================================
#                     Creating a Student Class
# ============================================================

class Student:
    
    def __init__(self, name, section):
        self.name = name
        self.section = section

    def display_info(self):
        print(f"{self.name} is an intelligent student in the class.")


# Creating an object of the Student class
student1 = Student("Raj", "A")

# Calling the method
student1.display_info()