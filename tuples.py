# tuples is a collection of different data types which is ordered and unchangeable. 
# writen in round brackets and once its created we cant change its values or use add,insert remove methods

empty_tuple=() 
#or
empty_tuple=tuple() 

tp1=('item1', 'item2', 'item3') #tuple with 3 items
fruits=('banana', 'orange', 'mango', 'lemon') #tuple with 4 items
print('length of fruits tuple: ', len(fruits))

#here also zero indexing
print('First fruit: ', fruits[0]) # Accessing the first item in the tuple


#we can check if an item exists in a tuple using the 'in' keyword
does_exist='banana' in fruits #true
print("Does banana exist in the fruits tuple? ", does_exist)

#and tuples can be joined as well
tp1=tp1+fruits
print('Joined tuple: ', tp1)

