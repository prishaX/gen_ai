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
full_sentence=first_word + space + second_word + space + third_word + space+ fourth_word
print(full_sentence)
company="Coding for all"
print(company)
print(len(company))
print(company.upper())
print(company.lower())
print(company.capitalize())
print(company.title())
print(company.swapcase())
print(company[0:7])
print(company.replace('Coding', 'Python'))
companies= 'Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon'
print(companies.split(','))
print(company[0])
print(company[10])
