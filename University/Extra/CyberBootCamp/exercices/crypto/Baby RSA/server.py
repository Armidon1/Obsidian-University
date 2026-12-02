from Crypto.Util.number import getPrime, bytes_to_long, GCD
import random
from os import getenv

FLAG = getenv("FLAG", "ccit{fake_flag}")

def generate_rsa_keys(bits = 32):
    p = getPrime(bits)
    q = p
    while q == p:
        q = getPrime(bits)
    N = p * q
    phi = (p-1) * (q-1)

    while True:
        e = random.randrange(2, phi)
        if GCD(e, phi) == 1:
            break

    d = pow(e, -1, phi)

    return p, q, N, phi, e, d

def main():
    p, q, N, phi, e, d = generate_rsa_keys(bits = 5)
    print(f'Welcome to the RSA CTF Tutorial!')
    print(f'1. Find N given p and q: p = {p}, q = {q}')
    print(f'Hint: N is the product of p and q.')
    user_input = input('Enter the value of N: ')
    if int(user_input) == N:
        print('Correct!')

    print(f'2. Calculate phi (φ)')
    print(f'Hint: Phi is (p - 1) * (q - 1).')
    user_input = input('Enter the value of phi (φ): ')
    if int(user_input) == phi:
        print('Correct!')

    print(f'3. Here is a value of e: {e}')
    print(f'Calculate d')
    print(f'Hint: d is the modular multiplicative inverse of e mod phi. (pow(e, -1, phi)))')
    user_input = input('Enter the value of d: ')
    if int(user_input) == d:
        print('Correct!')

    print("Now let's use some bigger numbers!")
    p, q, N, phi, e, d = generate_rsa_keys(bits = 256)

    m = random.randrange(2, N)
    print(f'4. Encrypt the message: {m}')
    print(f'Here is the public key: N = {N}, e = {e}')
    print(f'Hint: The ciphertext c is calculated as c = pow(m, e, N).')
    user_input = input('Enter the value of c: ')
    if int(user_input) == pow(m, e, N):
        print('Correct!')
    
    m = (b'RSA is easy!' + str(random.randrange(2, 10)).encode())
    print(f'5. Decrypt the ciphertext: {pow(bytes_to_long(m), e, N)}')
    print(f'Here is the private key: d = {d}')
    print(f'Hint: The plaintext m is calculated as m = pow(c, d, N).')
    user_input = input('Enter the value of m (as bytes): ')
    if user_input == m:
        print('Correct!')
        
    print(f'Great job! Here is your flag: {FLAG}')
        

if __name__ == '__main__':
    main()
