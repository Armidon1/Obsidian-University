#!/usr/bin/env python3
# =============================================================================
#  PATTERN CRYPTO (RSA) - CyberBootCamp
#  Canovaccio con tutti gli attacchi del programma di Crypto 2. Tengo i pezzi
#  che servono e cancello il resto. Le stesse funzioni, gia' testate, sono in
#  rsa_toolkit.py: qui le ho inline cosi' vedo i passaggi e modifico al volo.
#
#  COME SCEGLIERE (leggi SEMPRE come generano p, q, e e quanti c/N ci sono):
#    N piccolo (<=512 bit) ................. A) factordb / fattorizza
#    p, q vicini (next_prime) .............. B) Fermat
#    piu' moduli N1, N2, ... ............... C) gcd tra i moduli
#    q = formula di p (q=3p+1, ...) ........ D) equazione / ricerca binaria
#    dato p+q (o p-q) ...................... E) phi da somma
#    stesso m, stesso N, e diversi ......... F) common modulus
#    e piccolo (3) e m corto ............... G) radice intera (RSA senza mod)
#    stesso m, stesso e, N diversi ......... H) Hastad / CRT
#    oracolo che decifra tutto tranne c .... I) malleabilita'
# =============================================================================

from math import gcd, isqrt
from itertools import combinations
# sul MIO pc e' Cryptodome, non Crypto:
from Cryptodome.Util.number import long_to_bytes, bytes_to_long, getPrime, isPrime

e = 65537          # <--- quasi sempre dato; spesso 3 nelle challenge "exponent"

# -----------------------------------------------------------------------------
#  DATI DELLA CHALLENGE  (copia-incolla da out.txt / challenge.py)
# -----------------------------------------------------------------------------
N = 0
c = 0
# S = 0        # p+q, se dato
# e1, e2 = 0, 0
# Ns = [..]; cs = [..]   # per piu' destinatari

# -----------------------------------------------------------------------------
#  FINALE STANDARD: una volta trovati p e q (o phi), decifro e stampo la flag
# -----------------------------------------------------------------------------
def decifra(c, e, N, p=None, q=None, phi=None):
    if phi is None:
        phi = (p - 1) * (q - 1)
    d = pow(e, -1, phi)                 # inverso modulare, Python 3.8+
    return long_to_bytes(pow(c, d, N))

# =============================================================================
#  A) N TROPPO PICCOLO -> fattorizza
#     1) sempre prima: factordb.com  (molte challenge riusano moduli noti)
#     2) online: sagecell.sagemath.org -> factor(N)   /  alpertron ECM
#     3) qui sotto pollard rho, buono solo se un fattore e' piccolo
# =============================================================================
# import json, urllib.request
# with urllib.request.urlopen(f"http://factordb.com/api?query={N}", timeout=15) as r:
#     data = json.load(r)
# print("status:", data["status"])            # 'FF' = fattorizzato del tutto
# fattori = [int(f) for f, k in data["factors"] for _ in range(int(k))]
# print(fattori)
# # se due primi: p, q = fattori; print(decifra(c, e, N, p, q))
# # se multi-prime: phi = prod(f**(k-1)*(f-1)); usa decifra(..., phi=phi)

# def pollard_rho(n):
#     import random
#     if n % 2 == 0: return 2
#     x = y = 2; d = 1; cc = random.randrange(1, n)
#     while d == 1:
#         x = (x*x + cc) % n
#         y = (y*y + cc) % n; y = (y*y + cc) % n
#         d = gcd(abs(x - y), n)
#     return d if d != n else None
# p = pollard_rho(N); q = N // p
# print(decifra(c, e, N, p, q))

# =============================================================================
#  B) p e q VICINI -> Fermat:  N = a^2 - b^2 = (a-b)(a+b)
# =============================================================================
# def fermat(N):
#     a = isqrt(N)
#     if a*a < N: a += 1
#     while True:
#         b2 = a*a - N
#         b = isqrt(b2)
#         if b*b == b2:
#             return a - b, a + b
#         a += 1
# p, q = fermat(N)
# print(decifra(c, e, N, p, q))

# =============================================================================
#  C) FATTORI COMUNI tra moduli diversi -> gcd  (generatore di primi bacato)
# =============================================================================
# moduli = [N1, N2, N3]
# cs     = [c1, c2, c3]      # il ciphertext che mi interessa con il suo N
# for i, j in combinations(range(len(moduli)), 2):
#     g = gcd(moduli[i], moduli[j])
#     if g > 1:
#         print("comune tra", i, j, ":", g)
#         p = g; q = moduli[i] // g
#         print(decifra(cs[i], e, moduli[i], p, q))

# =============================================================================
#  D) q = FUNZIONE di p  (una sola incognita)
# -----------------------------------------------------------------------------
#  D1) relazione polinomiale -> equazione. Es. q = 3p + 2  ->  3p^2 + 2p - N = 0
# =============================================================================
# def quadratica(a, b, cc):                 # radici intere positive di a x^2 + b x + cc
#     D = b*b - 4*a*cc; s = isqrt(D)
#     if s*s != D: return []
#     return [(-b + s)//(2*a)] if (-b + s) % (2*a) == 0 else []
# p = quadratica(3, 2, -N)[0]; q = N // p
# print(decifra(c, e, N, p, q))

#  D2) relazione qualsiasi ma p*q(p) MONOTONA -> ricerca binaria
# def q_di_p(p): return p*p + 7            # <--- metti la relazione della challenge
# lo, hi = 1, N
# while lo <= hi:
#     mid = (lo + hi)//2; v = mid * q_di_p(mid)
#     if v == N: p = mid; break
#     if v < N:  lo = mid + 1
#     else:      hi = mid - 1
# print(decifra(c, e, N, p, q_di_p(p)))

# =============================================================================
#  E) LEAK di S = p + q  ->  phi = N - S + 1  (non serve nemmeno trovare p, q)
# =============================================================================
# S = 0
# phi = N - S + 1
# print(decifra(c, e, N, phi=phi))
# # se servono p, q: radici di x^2 - S x + N:
# # D = S*S - 4*N; s = isqrt(D); p = (S + s)//2; q = (S - s)//2

# =============================================================================
#  F) COMMON MODULUS: stesso m, stesso N, due e coprimi
#     xgcd(e1,e2)=(g,a,b): a*e1 + b*e2 = g.  Se g=1 -> m = c1^a * c2^b mod N
# =============================================================================
# def xgcd(a, b):
#     x0, y0, x1, y1 = 1, 0, 0, 1
#     while b:
#         k = a // b; a, b = b, a - k*b
#         x0, x1 = x1, x0 - k*x1; y0, y1 = y1, y0 - k*y1
#     return a, x0, y0
# g, a, b = xgcd(e1, e2)                      # g deve essere 1
# m = pow(c1, a, N) * pow(c2, b, N) % N       # pow gestisce esponenti negativi
# print(long_to_bytes(m))

# =============================================================================
#  G) ESPONENTE PICCOLO: e=3 e m corto, m^e < N  ->  il mod non agisce
#     m = radice e-esima INTERA di c  (mai c**(1/e): perde precisione)
# =============================================================================
# def iroot(x, n):                            # (radice, esatta?)
#     r = int(round(x ** (1.0/n)))
#     for cand in (r-1, r, r+1, r+2):
#         if cand >= 0 and cand**n == x:
#             return cand, True
#     # fallback bisezione per numeri enormi
#     lo, hi = 0, 1 << ((x.bit_length())//n + 2)
#     while lo < hi:
#         mid = (lo+hi)//2
#         if mid**n < x: lo = mid + 1
#         else: hi = mid
#     return lo, lo**n == x
# m, ok = iroot(c, e); print(ok, long_to_bytes(m))
# # se non esatta: m^e ha superato N di poco -> prova c + k*N:
# # for k in range(10000):
# #     m, ok = iroot(c + k*N, e)
# #     if ok: print(k, long_to_bytes(m)); break

# =============================================================================
#  H) HASTAD / CRT: stesso m, stesso e piccolo, moduli diversi (servono >= e)
#     CRT ricostruisce m^e esatto, poi radice e-esima intera
# =============================================================================
# def crt(resti, moduli):
#     M = 1
#     for mm in moduli: M *= mm
#     x = 0
#     for a, mm in zip(resti, moduli):
#         Mi = M // mm; x += a * Mi * pow(Mi, -1, mm)
#     return x % M
# K = crt(cs, Ns)                             # cs, Ns con almeno e elementi
# # m = iroot(K, e)[0]  (usa iroot del blocco G)
# # print(long_to_bytes(m))

# =============================================================================
#  I) MALLEABILITA': il server decifra tutto TRANNE la flag c
#     mando c' = c * k^e mod N ; ricevo k*m mod N ; divido per k
# =============================================================================
# k = 2
# c_mod = c * pow(k, e, N) % N                 # <-- invia questo al server
# # risposta = int(...)                        # quello che torna (k*m mod N)
# # m = risposta * pow(k, -1, N) % N
# # print(long_to_bytes(m))

# =============================================================================
#  NOTE / TRAPPOLE
#    - bytes_to_long / long_to_bytes: RSA lavora su interi, non byte.
#    - inverso modulare: pow(x, -1, n)  (Python 3.8+). Esiste solo se gcd(x,n)=1.
#    - se la flag esce "sporca", forse m era > N (padding?) o e non e' quello giusto.
#    - oracolo che cifra ma NON da' N: N = gcd(m1^e - c1, m2^e - c2, ...) con m piccoli.
#    - interazione col server remoto: usa pwntools (remote(HOST, PORT), sendline, recvline).
# =============================================================================
