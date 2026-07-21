
print("Welcome To Password Generator.")

name = input("Please enter your name:")

print(f"Hello, {name.strip().capitalize()} \nLet's create a strong password.")

valid_length = False

while valid_length == False:
    
    password_length =int(input("How many characters would you like your password to have? (8-16)"))

    if  8 <= password_length <= 16:

       valid_length = True
        
    else:

        print("Invalid input! Please enter a number between 1 and 16")

Invalid_option = False

while Invalid_option == False:

    include_uppercase = input("Include uppercase? (y/n)")

    if include_uppercase in ['y', 'yes', 'n', 'no']:


        Invalid_option = True

    else:

        print("Invalid option! Please enter (y/n)")    


Invalid_option = False

while Invalid_option == False:

    include_lowercase = input("Include lowercase? (y/n)")

    if include_lowercase in ['y', 'yes', 'n', 'no']:

        Invalid_option = True

    else:

        print("Invalid option! Please enter (y/n)")    



Invalid_option = False

while Invalid_option == False:

    include_numbers = input("Include numbers? (y/n)")

    if include_numbers in ['y', 'yes', 'n', 'no']:

        Invalid_option = True

    else:

        print("Invalid option! Please enter (y/n)")    

Invalid_option = False

while Invalid_option == False:

    include_special = input("Include special characters? (y/n)")

    if include_special in ['y', 'yes', 'n', 'no']:

        Invalid_option = True

    else:

        print("Invalid option! Please enter (y/n)")    


import string

uppercase = string.ascii_uppercase 
lowercase = string.ascii_lowercase
numbers = string.digits
special_characters = string.punctuation
final_choice = " "

if include_uppercase == 'y' or include_uppercase == 'yes' :

    final_choice = final_choice + uppercase

if include_lowercase == 'y' or include_lowercase == 'yes' :

    final_choice = final_choice + lowercase

if include_numbers == 'y' or include_numbers == 'yes' :

    final_choice = final_choice + numbers

if include_special == 'y' or include_special == 'yes' :

    final_choice = final_choice + special_characters


import random

x = " "
for length in range(password_length):

     x = x + random.choice(final_choice)

print(f"Great!\nYour password:\n{x}")



















