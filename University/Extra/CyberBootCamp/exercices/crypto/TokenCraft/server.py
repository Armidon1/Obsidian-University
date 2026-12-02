import os
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

SECRET_KEY = os.urandom(16)
FLAG = os.environ.get('FLAG', 'ccit{fake_flag}')

REGISTERED_USERS = {}

def AES_CBC_enc(data):
    # standard AES-CBC encryption
    IV = os.urandom(AES.block_size)
    cipher = AES.new(SECRET_KEY, AES.MODE_CBC, IV)
    padded_data = pad(data.encode(), AES.block_size)
    encrypted_data = cipher.encrypt(padded_data)
    return IV.hex() + encrypted_data.hex()

def AES_CBC_dec(encrypted_data_hex):
    # standard AES-CBC decryption
    IV = bytes.fromhex(encrypted_data_hex[:32])
    encrypted_data_hex = encrypted_data_hex[32:]
    cipher = AES.new(SECRET_KEY, AES.MODE_CBC, IV)
    padded_data = cipher.decrypt(bytes.fromhex(encrypted_data_hex))
    data = padded_data
    return data

def is_user_registered(username):
    return pad(username.encode(), 16) in REGISTERED_USERS

def register_user(username, is_admin=False):
    username = pad(username.encode(), 16)
    REGISTERED_USERS[username] = is_admin
    print(f"User '{username}' successfully registered.")

def login():
    token = input("Enter your auth token: ").strip()
    username = AES_CBC_dec(token)

    if username in REGISTERED_USERS:
        print(f"Welcome back, {username}!")
        return username, REGISTERED_USERS[username]
    else:
        print("Invalid auth token provided.")
        print(f"User '{username}' is not registered.")
        return None, None
    
def main():
    register_user('magicfrank00', is_admin=True)

    while True:
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        
        choice = input("Select an option: ")

        if choice == '1':
            username = input("Enter your desired username: ")
            if is_user_registered(username):
                print("Username already taken.")
                continue
            register_user(username, is_admin=False)
            print(f"Here is your auth token: {AES_CBC_enc(username)}")
        elif choice == '2':
            username, is_admin = login()
            if username is None:
                print("Login failed.")
            else:
                if is_admin:
                    print(f"Welcome back {username}! Here is your flag: {FLAG}")
                else:
                    print("You are not an admin. No flag for you.")

        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select a valid option.")

if __name__ == '__main__':
    main()
