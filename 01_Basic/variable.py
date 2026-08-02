# A variable declared inside a function and accessible only within that function.
def greet():
    name = "Prince"   # Local variable
    
# A variable declared outside all functions and accessible throughout the program.   
Name = "Python"   # Global variable

def greet():
    print(Name)
    
# Instance Variable(A variable that belongs to an object. It is defined using self inside a class.)
class Student:
    def __init__(self):
        self.name = "Tkinter"
        
# Class Variable (variable shared by all objects of a class.)
class Student:
    school = "ABC School"   # Class variable