#old style 
first_name = 'Prisha'
last_name = 'Verma'
language = 'Python'
formated_string = 'I am %s %s. I study %s' %(first_name, last_name, language)
print(formated_string)

#new style
first_word='thirty'
second_word='days'
third_word='of'
fourth_word='python'
formated_string = 'I am {} {}. I study {} days of {}'.format(first_name, last_name, first_word, fourth_word)
print(formated_string)

#exercises
space=' '
full_sentence=first_word + space + second_word + space + third_word + space+ fourth_word  #string concatenation
print(full_sentence)
company="Coding for all"
print(company)
print(len(company))
print(company.upper())
print(company.lower())
print(company.capitalize())
print(company.title())
print(company.swapcase())
print(company.replace('Coding', 'Python'))
companies= 'Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon'
print(companies.split(','))
print(company[0])
print(company[10])

#slicing 
print(company[0:6]) #starts at 0 but does not include 6
print(company[7:11]) #starts at 7 but does not include 11
print(company[:-3]) #includes all characters except the last 3
print(company[3:]) #starts at 7 and includes all characters after it

# reversing a string 
print(company[::-1]) #reverses the string

#common string methods
print(company.startswith('Coding')) #true
print(company.endswith('all')) #true
print(company.count('o')) #3, counts all occurances of 'o' in the string
print(company.find('C')) #0, returns the index of the first occurence of 'C'
print(company.find('for')) #7, returns the index of the first occurence of 'for'
print(company.rfind('l')) #12, returns the index of the last occurence of 'l' 
challenge = 'thirty days of python' 
print(challenge.strip('noth')) # 'irty days of py'

conjunction='You cannot end a sentence with because because because is a conjunction'
print(conjunction[31:55]) # 'because because because'

s='  Coding For All   '
s.lstrip()   # removes whitespace from LEFT only
s.rstrip()   # removes whitespace from RIGHT only
s.strip()    # removes whitespace from BOTH sides

libraries=['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print(libraries)
print(' # '.join(libraries)) #joins the list of libraries with a '#' in between each library
