#list is a collection of items in a particular order. It is mutable, meaning you can change its content without changing its identity. 
# Lists are defined by having values between square brackets [ ].
# also allows duplicate members\

lst=list() #empty list 
#or 
lst=[] #also empty list
print(len(lst)) #0, length of the list is 0

fruits=['banana', 'orange', 'mango', 'lemon'] 
print("Fruits list: ", fruits) #fruits list ke baad proper list print hoti jaise declare kari
print("Number of fruits: ", len(fruits))

#list can store different item types, including strings, integers, floats, booleans, and even other lists.
mixed_data_types=['prisha', 250, 5.6, True, 'python']
print("Mixed data types: ", mixed_data_types)

#zero indexing here as well
print("First fruit: ", fruits[0]) # Accessing the first item in the list
print("Last fruit: ", fruits[-1]) # Accessing the last item in the list
print("Second last fruit: ", fruits[-2]) # Accessing the second last item in the list

# in positive indexing, the 
# first item has an index of 0, the second item has an index of 1, and so on. 
# in negative indexing, the last item has an index of -1, the second last item has an index of -2, and so on.

#checking items in a list- 
does_exist='banana' in fruits #true
print("Does banana exist in the fruits list? ", does_exist)

#to add items in a list-
fruits.append('kiwi') #adds kiwi to the end of the list
print("Fruits list after adding kiwi: ", fruits)

#inserting elements in a list at a specific index
fruits.insert(2, 'grapes') #inserts grapes at index 2
print("Fruits list after inserting grapes at index 2: ", fruits)

#removing items from a list-
fruits.remove('orange') #removes orange from the list
print("Fruits list after removing orange: ", fruits)    
#removing using pop-
fruits.pop() #removes the last item from the list
print("Fruits list after popping the last item: ", fruits)
#removing using del-
del fruits[0] #removes the first item from the list
print("Fruits list after deleting the first item: ", fruits)

#clear method empties the list
#fruits.clear() #removes all items from the list

#copying a list-
fruits_copy=fruits.copy() #creates a copy of the fruits list
print("Copy of fruits list: ", fruits_copy)

#lists can be joined using + operator 
joined_lists=fruits+fruits_copy

#finding index of an item in a list-
index_of_mango=fruits.index('mango') #returns the index of mango in the list
print("Index of mango in the fruits list: ", index_of_mango)

#reversing a list-       
fruits.reverse() #reverses the order of items in the list
print("Fruits list after reversing: ", fruits)

#sorting a list-
fruits.sort() #sorts the items in the list in ascending order
#reverse sorting a list-    
fruits.sort(reverse=True) #sorts the items in the list in descending order


#getting the middle item of the list- 
print(fruits[len(fruits)//2]) #prints the middle item of the list

#Join the it_companies with a string '#;  '
it_companies = ['Google', 'Facebook', 'Microsoft', 'Apple']
print('#;  '.join(it_companies))

