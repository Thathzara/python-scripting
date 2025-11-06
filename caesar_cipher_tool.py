import string

#Encrypts message using Caesar cipher
def caesar_encrypt(message, key):
    shift = key % 26 #Shift value within 0-25
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase

    #Shift lowercase and uppercase letters by shift amount
    trans_lower = lower[shift:] + lower[:shift]
    trans_upper = upper[shift:] + upper[:shift]

    #Create translation table for both cases
    table = str.maketrans(lower + upper, trans_lower + trans_upper)
    return message.translate(table)

#Decrypts message using Caesar cipher
def caesar_decrypt(encrypted_message, key):
    shift = (-key) % 26 #Reverse shift for decryption
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    trans_lower = lower[shift:] + lower[:shift]
    trans_upper = upper[shift:] + upper[:shift]
    table = str.maketrans(lower + upper, trans_lower + trans_upper)
    return encrypted_message.translate(table)

#Gets integer input
def _get_int(prompt):
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Please enter an integer for the key.")

# Main program loop
def main():
    while True:
        #ask user for action
        choice = input("Choose: (e)ncrypt, (d)ecrypt, (q)uit: ").strip().lower()
        
        if choice in ("q", "quit"):
            print("Goodbye.")
            break
        
        if choice not in ("e", "encrypt", "d", "decrypt"):
            print("Invalid choice, try again.")
            continue

        #Get message and key from user
        message = input("Enter message: ")
        key = _get_int("Enter key (integer): ")

        #Encrypt or decrypt based on user choice
        if choice.startswith("e"):
            result = caesar_encrypt(message, key)
            print("Result (encrypted):", result)
        else:
            result = caesar_decrypt(message, key)
            print("Result (decrypted):", result)
        print() #Print blank line for readability

#Run main program
if __name__ == "__main__":
    main()