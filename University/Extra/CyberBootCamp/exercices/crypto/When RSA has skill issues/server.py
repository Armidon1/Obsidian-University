import os
from Crypto.Util.number import getPrime, bytes_to_long, long_to_bytes

def generate_key_pair():
    p = getPrime(1024)
    q = getPrime(1024)
    n = p * q
    e = 65537
    d = pow(e, -1, (p - 1) * (q - 1))
    return n, e, d

def encrypt(m, e, n):
    return pow(m, e, n)

def decrypt(c, d, n):
    return pow(c, d, n)

def display_banner():
    banner = """
    ******************************************
    *   I can encrypt and decrypt anything!  *
    ******************************************
    """

    print(banner)

def main():
    n, e, d = generate_key_pair()
    display_banner()

    print("Here is my public key:")
    print(f"n = {n}")
    print(f"e = {e}")

    while True:
        print("Menu:")
        print("1. Encrypt")
        print("2. Decrypt")
        print("3. Encrypt Flag")
        print("4. Quit")

        choice = input("Enter your choice (1-4): ")

        if choice == '4':
            print("Goodbye!")
            break

        if choice == '1':
            message = int(input("Enter the message to encrypt: "))
            ciphertext = encrypt(message, e, n)
            print(f"Encrypted message: {ciphertext}")

        elif choice == '2':
            ciphertext = int(input("Enter the ciphertext to decrypt: "))
            decrypted_text = decrypt(ciphertext, d, n)

            if decrypted_text == bytes_to_long(flag.encode()):
                encrypted_flag = encrypt(bytes_to_long(flag.encode()), e, n)
                print(f"Flag detected! Will not give to you ahah")
            else:
                print(f"Decrypted message: {str(decrypted_text)}")

        elif choice == '3':
            encrypted_flag = encrypt(bytes_to_long(flag.encode()), e, n)
            print(f"Encrypted flag: {str(encrypted_flag)}")

        else:
            print("Invalid choice. Please enter a number between 1 and 4.")

if __name__ == "__main__":
    flag = os.getenv("FLAG", "ccit{fake_flag}")
    main()
