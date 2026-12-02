from Crypto.Util.number import getPrime, bytes_to_long
from secret import flag

p = getPrime(1024)
q = getPrime(1024)
n = p * q

def encrypt(m, e):
    if e in range(17):
        return "Invalid choice of e"
    
    c = pow(m, e, n)
    return c

print("Welcome to the RSA Oracle!")
print("Textbook RSA is so broken that I don't even need a decryption function")
print("Choose any 'e' you want and I will encrypt your message for you")

for _ in range(2):
    try:
        choice = int(input("Choose an option:\n1: Encrypt flag\n2: Encrypt custom message\nEnter your choice: "))
        if choice == 1:
            e = int(input("Enter your choice of 'e' for flag encryption: "))
            ciphertext = encrypt(bytes_to_long(flag.encode()), e)
            print("Ciphertext:", ciphertext)
        elif choice == 2:
            message = int(input("Enter the message you want to encrypt (as integer): "))
            e = int(input("Enter your choice of 'e' for custom message encryption: "))
            ciphertext = encrypt(message, e)
            print("Ciphertext:", ciphertext)
        else:
            print("Invalid choice. Please choose 1 or 2.")
    except ValueError:
        print("Invalid input. Please enter valid integers for 'e' and choice.")