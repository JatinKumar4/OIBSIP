import random
import string

def generate_password():
    print(" Password Generator")
    length = int(input("Enter desired password length: "))
    
    if length < 6:
        print("Password length should be at least 6 characters.")
        return

    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    
    print(f"Generated Password: {password}")

if __name__ == "__main__":
    generate_password()