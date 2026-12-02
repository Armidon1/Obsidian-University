#!/usr/bin/env python3
"""
RSA toolkit — attacchi del programma di Crypto 2 (CyberBootCamp).

Solo Python standard + pycryptodome (Cryptodome o Crypto). Niente gmpy2/sage.

Uso tipico in una challenge:

    from rsa_toolkit import *
    p, q = fermat(N)                 # oppure gcd_moduli, da_formula, ...
    print(decrypt_pq(c, e, p, q))

Lancia `python3 rsa_toolkit.py` per i test su esempi giocattolo.

Come scegliere l'attacco:
  N piccolo / "key size"                 -> factordb(N), pollard_rho(N), oppure Sage online
  p, q vicini (next_prime)               -> fermat(N)
  piu' moduli                            -> gcd_moduli([N1, N2, ...])
  q = f(p) formula nota                  -> da_quadratica(a, b, c) o ricerca_binaria(N, q_di_p)
  leak di p+q                            -> phi_da_somma(N, S)
  stesso m, stesso N, e diversi          -> common_modulus(c1, c2, e1, e2, N)
  e piccolo, m corto (m^e < N)           -> radice_senza_mod(c, e)
  stesso m, stesso e, N diversi (>= e)   -> hastad([c1..], [N1..], e)
  oracolo che decifra tutto tranne c     -> malleabilita_payload / malleabilita_recupera
  oracolo che cifra ma non da' N         -> recupera_N([(m1,c1),(m2,c2),...], e)
"""
from math import gcd, isqrt
from itertools import combinations
import random

try:
    from Cryptodome.Util.number import long_to_bytes, bytes_to_long
except ImportError:
    from Crypto.Util.number import long_to_bytes, bytes_to_long


# ---------------------------------------------------------------- base

def to_bytes(m):
    """Intero -> bytes (la flag)."""
    return long_to_bytes(m)


def decrypt_pq(c, e, p, q):
    """Decifra conoscendo p e q. Restituisce bytes."""
    return decrypt_phi(c, e, (p - 1) * (q - 1), p * q)


def decrypt_phi(c, e, phi, N):
    """Decifra conoscendo phi(N)."""
    d = pow(e, -1, phi)
    return long_to_bytes(pow(c, d, N))


def decrypt_fattori(c, e, fattori, N):
    """Multi-prime RSA: fattori = lista di primi (anche ripetuti, es. [p, p, q]).
    phi = prod p^(k-1) * (p-1)."""
    from collections import Counter
    phi = 1
    for p, k in Counter(fattori).items():
        phi *= p ** (k - 1) * (p - 1)
    return decrypt_phi(c, e, phi, N)


def xgcd(a, b):
    """Euclide esteso: (g, x, y) con a*x + b*y = g (come xgcd di Sage)."""
    x0, y0, x1, y1 = 1, 0, 0, 1
    while b:
        k = a // b
        a, b = b, a - k * b
        x0, x1 = x1, x0 - k * x1
        y0, y1 = y1, y0 - k * y1
    return a, x0, y0


def iroot(x, n):
    """Radice n-esima intera: (r, esatta) come gmpy2.iroot."""
    if x < 0:
        raise ValueError("x negativo")
    if x < 2:
        return x, True
    # stima iniziale con bit_length, poi Newton
    r = 1 << ((x.bit_length() + n - 1) // n)
    while True:
        s = ((n - 1) * r + x // r ** (n - 1)) // n
        if s >= r:
            break
        r = s
    while r ** n > x:
        r -= 1
    while (r + 1) ** n <= x:
        r += 1
    return r, r ** n == x


def crt(resti, moduli):
    """Teorema Cinese del Resto (moduli a due a due coprimi).
    Restituisce x mod prod(moduli), come crt di Sage."""
    x, M = 0, 1
    for m in moduli:
        M *= m
    for a, m in zip(resti, moduli):
        Mi = M // m
        x += a * Mi * pow(Mi, -1, m)
    return x % M


# ------------------------------------------------- fattorizzare N

def factordb(N):
    """Chiede a factordb.com la fattorizzazione di N (serve internet).
    Restituisce lista di fattori (con ripetizioni) o None se non noto.
    Stato 'FF' = fattorizzato completamente."""
    import json
    import urllib.request
    url = f"http://factordb.com/api?query={N}"
    with urllib.request.urlopen(url, timeout=15) as r:
        data = json.load(r)
    print("[factordb] status:", data.get("status"))
    if data.get("status") not in ("FF",):
        return None
    out = []
    for f, k in data["factors"]:
        out += [int(f)] * int(k)
    return out


def pollard_rho(N, limite=10**7):
    """Trova UN fattore non banale di N (va bene se un fattore e' piccolo,
    fino a ~30-40 bit in tempi umani). Per N seri usare factordb o Sage."""
    if N % 2 == 0:
        return 2
    for _ in range(20):
        x = y = random.randrange(2, N)
        c = random.randrange(1, N)
        d = 1
        it = 0
        while d == 1 and it < limite:
            x = (x * x + c) % N
            y = (y * y + c) % N
            y = (y * y + c) % N
            d = gcd(abs(x - y), N)
            it += 1
        if 1 < d < N:
            return d
    return None


def fermat(N, max_iter=10**7):
    """p e q vicini: N = a^2 - b^2. Restituisce (p, q) o None."""
    a = isqrt(N)
    if a * a < N:
        a += 1
    for _ in range(max_iter):
        b2 = a * a - N
        b = isqrt(b2)
        if b * b == b2:
            return a - b, a + b
        a += 1
    return None


def gcd_moduli(moduli):
    """Primi condivisi tra moduli diversi.
    Restituisce dict {indice: (p, q)} per i moduli rotti."""
    rotti = {}
    for (i, A), (j, B) in combinations(enumerate(moduli), 2):
        g = gcd(A, B)
        if 1 < g < min(A, B) or (g > 1 and A != B):
            rotti[i] = (g, A // g)
            rotti[j] = (g, B // g)
    return rotti


def da_quadratica(a, b, c):
    """Radici intere positive di a*x^2 + b*x + c = 0.
    Es. q = 3p + 2  ->  3p^2 + 2p - N = 0  ->  da_quadratica(3, 2, -N)."""
    delta = b * b - 4 * a * c
    s = isqrt(delta)
    if s * s != delta:
        return []
    sol = []
    for num in (-b + s, -b - s):
        if num % (2 * a) == 0 and num // (2 * a) > 0:
            sol.append(num // (2 * a))
    return sol


def ricerca_binaria(N, q_di_p, lo=1, hi=None):
    """q = f(p) con p*f(p) crescente. q_di_p: funzione p -> q (interi!).
    Restituisce (p, q) o None."""
    if hi is None:
        hi = N
    while lo <= hi:
        mid = (lo + hi) // 2
        v = mid * q_di_p(mid)
        if v == N:
            return mid, q_di_p(mid)
        if v < N:
            lo = mid + 1
        else:
            hi = mid - 1
    return None


def phi_da_somma(N, S):
    """Leak di S = p + q: phi = N - S + 1. Restituisce (phi, p, q)."""
    phi = N - S + 1
    # p, q radici di x^2 - S x + N
    r = da_quadratica(1, -S, N)
    p, q = (r + [None, None])[:2] if len(r) >= 2 else (None, None)
    return phi, p, q


def p_q_da_phi(N, phi):
    """Se conosci phi (o d), ricavi p e q: S = N - phi + 1."""
    return da_quadratica(1, -(N - phi + 1), N)


# ------------------------------------------- senza fattorizzare

def common_modulus(c1, c2, e1, e2, N):
    """Stesso m, stesso N, esponenti coprimi. Restituisce m (intero).
    Se gcd(e1,e2) = g > 1 ottieni m^g: poi prova radice_senza_mod(., g)."""
    g, a, b = xgcd(e1, e2)
    mg = pow(c1, a, N) * pow(c2, b, N) % N
    if g != 1:
        print(f"[common_modulus] gcd(e1,e2) = {g}: restituisco m^{g} mod N")
    return mg


def radice_senza_mod(c, e, N=None, max_k=0):
    """e piccolo e m^e < N: m = c^(1/e). Restituisce m o None.
    max_k > 0 prova anche m^e = c + k*N per k piccoli (m^e di poco > N)."""
    for k in range(max_k + 1):
        x = c + k * N if k else c
        r, ok = iroot(x, e)
        if ok:
            return r
    return None


def hastad(cs, Ns, e):
    """Stesso m, stesso e, moduli diversi (servono >= e ciphertext).
    Restituisce m o None."""
    K = crt(cs, Ns)
    r, ok = iroot(K, e)
    return r if ok else None


def malleabilita_payload(c, e, N, k=2):
    """Oracolo che decifra tutto tranne c: manda c' = c * k^e mod N."""
    return c * pow(k, e, N) % N


def malleabilita_recupera(risposta, N, k=2):
    """Dalla risposta dell'oracolo (k*m mod N) ricava m."""
    return risposta * pow(k, -1, N) % N


def recupera_N(coppie, e):
    """Oracolo di cifratura senza N: coppie [(m, c), ...] con m scelti da te.
    N divide m^e - c per ogni coppia -> gcd. Con 2-3 coppie basta di solito.
    Consiglio: m = 2, 3, 5 (piccoli) ed e noto."""
    g = 0
    for m, c in coppie:
        g = gcd(g, pow(m, e) - c)
    # togli eventuali fattori piccoli spuri
    for f in range(2, 1000):
        while g % f == 0 and g // f > 1 and g > 2**64:
            g //= f
    return g


# ------------------------------------------------------------ test

if __name__ == "__main__":
    from Cryptodome.Util.number import getPrime
    try:
        from Cryptodome.Util.number import isPrime
    except ImportError:
        from Crypto.Util.number import isPrime

    def next_prime(x):
        x += 1
        while not isPrime(x):
            x += 1
        return x

    flag = b"ccit{t00lk1t_0k}"
    m = bytes_to_long(flag)
    e = 65537

    # base
    p, q = getPrime(256), getPrime(256)
    N = p * q
    c = pow(m, e, N)
    assert decrypt_pq(c, e, p, q) == flag
    assert decrypt_fattori(c, e, [p, q], N) == flag
    print("[ok] decrypt_pq / decrypt_fattori")

    # multi-prime con primi piccoli + pollard rho
    ps = [getPrime(32) for _ in range(8)]
    Nm = 1
    for x in ps:
        Nm *= x
    cm = pow(m, e, Nm)
    fatt, rest = [], Nm
    while rest > 1:
        if isPrime(rest):
            fatt.append(rest)
            break
        f = pollard_rho(rest)
        fatt.append(f)
        rest //= f
    assert decrypt_fattori(cm, e, fatt, Nm) == flag
    print("[ok] pollard_rho multi-prime")

    # fermat
    p = getPrime(512)
    q = next_prime(p)
    N = p * q
    c = pow(m, e, N)
    pp, qq = fermat(N)
    assert decrypt_pq(c, e, pp, qq) == flag
    print("[ok] fermat")

    # gcd moduli
    p, q1, q2 = getPrime(256), getPrime(256), getPrime(256)
    N1, N2, N3 = p * q1, p * q2, getPrime(256) * getPrime(256)
    c1 = pow(m, e, N1)
    rotti = gcd_moduli([N1, N2, N3])
    assert 0 in rotti and 1 in rotti and 2 not in rotti
    assert decrypt_pq(c1, e, *rotti[0]) == flag
    print("[ok] gcd_moduli")

    # q = 3p + 2  (3p+1 sarebbe sempre pari)
    while True:
        p = getPrime(256)
        if isPrime(3 * p + 2):
            break
    N = p * (3 * p + 2)
    c = pow(m, e, N)
    (pp,) = da_quadratica(3, 2, -N)
    assert decrypt_pq(c, e, pp, N // pp) == flag
    print("[ok] da_quadratica")

    # ricerca binaria con relazione monotona (q = p^2 + 7, non primo: test aritmetico)
    p = getPrime(128)
    N = p * (p * p + 7)
    assert ricerca_binaria(N, lambda x: x * x + 7)[0] == p
    print("[ok] ricerca_binaria")

    # leak p+q
    p, q = getPrime(256), getPrime(256)
    N = p * q
    c = pow(m, e, N)
    phi, pp, qq = phi_da_somma(N, p + q)
    assert decrypt_phi(c, e, phi, N) == flag and {pp, qq} == {p, q}
    print("[ok] phi_da_somma")

    # common modulus
    N = getPrime(512) * getPrime(512)
    e1, e2 = 65537, 17
    mm = common_modulus(pow(m, e1, N), pow(m, e2, N), e1, e2, N)
    assert to_bytes(mm) == flag
    print("[ok] common_modulus")

    # e = 3 senza mod
    c = pow(m, 3, N)
    assert to_bytes(radice_senza_mod(c, 3)) == flag
    print("[ok] radice_senza_mod")

    # hastad e = 3
    Ns = [getPrime(256) * getPrime(256) for _ in range(3)]
    cs = [pow(m, 3, n) for n in Ns]
    assert to_bytes(hastad(cs, Ns, 3)) == flag
    print("[ok] hastad")

    # malleabilita
    p, q = getPrime(512), getPrime(512)
    N, phi = p * q, (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    c = pow(m, e, N)
    c2 = malleabilita_payload(c, e, N)
    risposta = pow(c2, d, N)          # quello che farebbe l'oracolo
    assert to_bytes(malleabilita_recupera(risposta, N)) == flag
    print("[ok] malleabilita")

    # recupera N
    coppie = [(x, pow(x, e, N)) for x in (2, 3, 5)]
    assert recupera_N(coppie, e) == N
    print("[ok] recupera_N")

    print("\nTutti i test passati.")
