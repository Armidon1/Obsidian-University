from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
import os

KEY = os.urandom(16)
FLAG = os.getenv("FLAG", "ccit{FAKE_FLAG_FAKE_FLAG_FAKE_FLAG}")

def encrypt(plaintext):
    cipher = AES.new(KEY, AES.MODE_ECB)
    return cipher.encrypt(pad(plaintext + FLAG.encode(), 16))

def main():
    print("Greetings! I'm diving into the world of encryption and trying out my new encryption service.")
    print("I've been exploring AES, a supposedly super-secure encryption algorithm.")
    print("To make things interesting, I always pad my messages with some extra data.")
    print("I trust AES to keep my secrets safe. What could possibly go wrong, right?")
    
    while True:
        message = input("Enter a message to encrypt (type 'exit' to quit): ").encode()
        
        if message.lower() == 'exit':
            break

        ciphertext = encrypt(message)
        print(f"Encrypted Message: {ciphertext.hex()}")

if __name__ == "__main__":
    main()
