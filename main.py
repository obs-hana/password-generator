
print("Welcome To Password Generator.")

name = input("Please enter your name:")

print(f"Hello, {name.strip().capitalize()} \nLet's create a strong password.")

password_length =int(input("How many characters would you like your password to have? (8-16)"))

include_uppercase = input("Include uppercase? (y/n)")

include_lowercase = input("Include lowercase? (y/n)")

include_numbers = input("Include numbers? (y/n)")

include_special = input("Include special characters? (y/n)")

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

print(f"Your password:\n {x}")



















