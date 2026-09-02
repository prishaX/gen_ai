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

