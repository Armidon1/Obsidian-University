from Crypto.Util.number import *

flag = "REDACTED"

p = getPrime(4096)
q = getPrime(4096)

n = p * q
e = 47

print('n =', n)
print('e =', e)
print('c =',pow(bytes_to_long(flag.encode()), e, n))
