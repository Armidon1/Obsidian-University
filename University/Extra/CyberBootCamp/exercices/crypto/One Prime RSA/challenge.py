from Crypto.Util.number import inverse, getPrime, bytes_to_long, long_to_bytes
flag = 'ccit{Just_N-1_as_Ph1_l0l}'

p = getPrime(1024)

n = p
e = 65537
c = pow(bytes_to_long(flag.encode()), e, n)
print(f"n = {n}")
print(f"e = {e}")
print(f"c = {c}")


