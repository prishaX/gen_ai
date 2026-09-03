print(10)
print(3 + 2)   
print(3 - 2)   
print(3 * 2)   
print(3 / 2)   #gives float division
print(3 ** 2)   #exponentiation
print(3 % 2)   
print(3 // 2)  #gives int division

print(type(10))                  
print(type(1 + 3j))           
print(type('Asabeneh'))         
print(type([1, 2, 3]))           
print(type({'name':'Asabeneh'})) 
print(type({9.8, 3.14, 2.7}))    
print(type((9.8, 3.14, 2.7)))    
print(type(3 == 3))             
print(type(3 >= 3))             

len('hello world!') #also counts spaces

#method of taking input
first_name = input('Enter your name:') #takes input from user
print('First name:', first_name) 
print('Length of your first name:', len(first_name))

print(not 3 > 2)     # False - because 3 > 2 is true, then not True gives False
print(not True)      # False - Negation, the not operator turns true to false
print(not False)     # True
print(not not True)  # True
print(not not False) # False

multiline_string = '''I am a teacher and enjoy teaching.
I didn't find anything as rewarding as empowering people.
That is why I created 30 days of python.'''
print(multiline_string)

# Another way of doing the same thing
multiline_string = """I am a teacher and enjoy teaching.
I didn't find anything as rewarding as empowering people.
That is why I created 30 days of python."""
print(multiline_string)



