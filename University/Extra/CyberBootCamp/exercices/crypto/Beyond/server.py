#!/usr/bin/env python3

import secrets

from Crypto.Cipher import AES

KEY = secrets.token_bytes(32)
COUNTER: int = int.from_bytes(secrets.token_bytes(AES.block_size), "little")
with open("message.txt", "rb") as f:
    ACIENT_TEXT = f.read()


def get_and_increment_counter_block() -> bytes:
    global COUNTER
    out = COUNTER.to_bytes(AES.block_size, "little")
    COUNTER = (COUNTER + 1) % (2 ** (AES.block_size * 8))
    return out


def encrypt(data: bytes) -> bytes:
    iv = get_and_increment_counter_block()
    return iv + AES.new(KEY, AES.MODE_CFB, iv).encrypt(data)


print("You are lost in a dark place.")
print("But you can feel it is getting near...")
print("It calls to you but you don't understand it...")
print(encrypt(ACIENT_TEXT).hex())

try:
    while True:
        response = input("How do you respond? ")
        echo = encrypt(bytes.fromhex(response))
        print(f"You responded and {echo.hex()} echoes back...")
except:
    pass

print("Nothing more happen... Only silence remains...")
