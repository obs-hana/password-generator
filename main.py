
print("Welcome To Password Generator.")

name = input("Please enter your name:")

print(f"Hello, {name.strip().capitalize()} \nLet's create a strong password.")

valid_length = False

while valid_length == False:
    
    password_length =int(input("How many characters would you like your password to have? (8-16)"))

    if  8 <= password_length <= 16:

       valid_length = True
        
    else:

        print("Invalid input! Please enter a number between 8 and 16")

def ask(question):

    invalid_option = False

    while invalid_option == False:

            x = input(question)

            if x in ['y', 'yes', 'n', 'no']:

                invalid_option = True

                return x

            else:

                print("Invalid option! Please enter (y/n)")    

include_uppercase = ask("Include uppercase? (y/n)")
include_lowercase = ask("Include lowercase? (y/n)")
include_numbers = ask("Include numbers? (y/n)")
include_special = ask("Include special characters? (y/n)")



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

if final_choice == " ":

    print(f"Error: Please select at least one chracter type to generate a password.")


else:

    import random

    password = " "

    for length in range(password_length):

        password = password + random.choice(final_choice)

    print(f"Great!\nYour password:\n{password}")




















