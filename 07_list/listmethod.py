# List (A list is a collection of items in a particular order)
car = ['engine', 'body' , 'Red', 'Lock', 'Brand']
print(car)
# print("\n")
# Accessing Elements in a List (using indexing)
print(car[0])#indexing always start from 0 not 1.
print(car[2])
print(car[3])
print(car[0].title())

print(car[-1]) # [-1] always return last item of the list

# Using Individual Values from a List
car_1 = ['engine', 'body' , 'red', 'Lock', 'Brand']
message = f"My fav color is {car_1[2].title()}."
print(message)

# Modifying, Adding, and Removing Elements
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles)

motorcycles[0]='ducati' # the value of this first item after the list has been created:
print(motorcycles)

motorcycles.append('ducati') #adding element to a list(Appending Elements to the End of a List)
print(motorcycles)

# Inserting Elements into a List
motorcycles.insert(0, 'ducati')
print(motorcycles)

# Removing an Item Using the del Statement
del motorcycles[0]
print(motorcycles)

# Removing an Item Using the pop() Method

popped_motorcycle = motorcycles.pop() #The pop() method removes the last item in a list
print(motorcycles)
print(popped_motorcycle)

# Popping Items from Any Position in a List
motorcycless = ['honda', 'yamaha', 'suzuki']
first_owned = motorcycless.pop(0)
print(f"The first motorcycle I owned was a {first_owned.title()}.")

# Removing an Item by Value

Motorcycles = ['honda', 'yamaha', 'suzuki', 'ducati']
print(Motorcycles)
Motorcycles.remove('ducati')
print(Motorcycles)

# Sorting a List Permanently with the sort() Method
bike = ['Honda','Bajaj','Hero'] 
bike.sort() #Python’s sort() method makes it relatively easy to sort a list.
print(bike)
bike.sort(reverse=True) #Again, the order of the list is permanently changed:
print(bike)

# Sorting a List Temporarily with the sorted() Function
'''The sorted() function lets you display your list
in a particular order, but doesn’t affect the actual order of the list.'''
carx = ['bmw', 'audi', 'toyota', 'subaru']
print("Here is the original list:")
print(carx)
print("\nHere is the sorted list:")
print(sorted(carx))
print("\nHere is the original list again:")
print(carx)

# Printing a List in Reverse Order
name = ['james','rock','jamy','rocky']
print(name)
name.reverse()
print(name)

# Finding the Length of a List
print(len(name))

#slicing in list 
player = ['sachin','rohit','abhishek','ajay','abhi']
print(player[0:3])
print(player[:3]) #Without a starting index, Python starts at the beginning of the list:
print(player[2:]) #Python returns all items from the third item through the end of the list:
print(player[-3:]) #This prints the names of the last three players and will continue to work as the list of players changes in size.

#Copying a List
my_foods = ['pizza', 'falafel', 'carrot cake']
friend_foods = my_foods [:]
print("My favorite foods are:")
print(my_foods)
print("\nMy friend's favorite foods are:")
print(friend_foods)







