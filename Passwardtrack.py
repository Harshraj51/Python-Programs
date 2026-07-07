import os
from random import choice

password = input("Enter password: ")
keys = list("abcdefghijklmnopqrstuvwxyz0123456789")

guess = ""
while guess != password:
    guess = "".join(choice(keys) for _ in range(len(password)))
    print(guess)
    print("Attacking... please wait!")
    # os.system("cls")  # optional

print(f"The password is: {guess}")
print("Password cracked!")