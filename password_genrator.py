import random
import string

length = int(input("enter the length :"))

characters = string.ascii_letters + string.digits + string.punctuation

password = ""

if length < 6:
    print("password lenth shuld be atleast 6 characters ")
elif length > 20:
    print("your password length is too long keep it under 20 charters ")
else:
    for i in range(length):
        password += random.choice(characters)
    print("generated password:", password)

    
    