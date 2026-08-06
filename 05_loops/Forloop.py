# Looping Through an Entire List
students = ['azad','rock','rahul','jenny']
for st in students:
    print(st)
    
# Doing More Work Within a for Loop
print(f"{st.title()}, all are good student !")

# Indenting Unnecessarily
# message = "Hello Python world!"
#   print(message)

# Using the range() Function
#Python’s range() function makes it easy to generate a series of numbers. 

for value in range(1,10):
    print(value)
 
 
#Using range() to Make a List of Numbers
number = list(range(1,9))
print(number)
  
#print even number 
even_number = list(range(2,11,2))
print(even_number)

# print exponent (sqaure)
squares = []
for value in range(1, 11):
    square = value ** 2
    squares.append(square)
print(squares)

#Simple Statistics with a List of Numbers
digit = [1,3,4,5,5,6,7,8,9]
print(min(digit))
print(max(digit))
print(sum(digit))

#(List Comprehension) is a short and efficient way to create a list in Python using a single line of code
squares = [value**2 for value in range(1, 11)]
print(squares)

#Looping Through a Slice
#Instead of looping through the entire list of players, Python loops through only the first three names
players = ['sachin','rohit','abhishek','ajay','abhi']
for player in players[:3]:
    print(player.title())
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    