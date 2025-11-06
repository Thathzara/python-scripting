import random
import string

def generate_password(length: int = 10):

    #Create a pool of all possible characters
    alphabet = string.ascii_letters + string.digits + string.punctuation
    
    # Randomly select characters from the pool to form the password
    password = ''.join(random.choice(alphabet) for _ in range(length))
    
    return password

# Generate a password using the function
password = generate_password()
print(f'Generated password: {password}')
