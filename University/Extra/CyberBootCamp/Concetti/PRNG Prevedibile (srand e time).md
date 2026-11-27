---
title: PRNG Prevedibile (srand e time)
tags:
  - cyberbootcamp
  - concetto
  - pwn
  - cryptography
---

# PRNG Prevedibile (srand e time)

> [!summary] In breve
> `rand()` del C è **pseudo**-casuale: dato il seme, la sequenza è deterministica. Se il programma fa `srand(time(NULL))`, il seme è solo il **tempo corrente in secondi** — un valore che l'attaccante conosce. Quindi può riprodurre la stessa sequenza (e password, token, ecc.) riseminando con lo stesso tempo.

## I tre pezzi

- **`time(NULL)`** → secondi dall'epoch Unix (1970-01-01 UTC), come intero. Cambia una volta al secondo ed è pubblico (il tuo orologio ≈ quello del server).
- **`srand(seed)`** → inizializza lo stato del generatore. Stesso `seed` ⇒ stessa sequenza di `rand()`, su qualsiasi macchina con la **stessa libc**. Senza `srand`, glibc parte come `srand(1)` (sequenza fissa).
- **`rand()`** → prossimo numero in `[0, 2^31-1]`, avanza lo stato.

Il difetto: `srand(time(NULL))` usa un seme **non segreto e a bassa entropia**. Per un segreto serve un PRNG crittografico seminato da `/dev/urandom` (`getrandom`), non `rand`/`time`.

## Attacco

1. il server all'avvio fa `srand(time(NULL))` → seme = timestamp di quel secondo;
2. leggi l'ora corrente (`int(time.time())`), uguale a meno di qualche secondo;
3. rifai `srand(seme)` e **le stesse chiamate a `rand()`** del programma → stesso output;
4. per lo sfasamento di clock, prova una **finestra di semi** (`now-3 … now+1`).

### Riprodurre `rand()` esatto: usa la libc, non `random` di Python

L'algoritmo di `rand()` di glibc è diverso da quello di `random` di Python, quindi `random.seed()` **non** dà la stessa sequenza. Due modi per avere quella giusta:

```python
import ctypes
libc = ctypes.CDLL("libc.so.6")          # oppure la tua .so compilata dal sorgente
def rand_seq(seed, n):
    libc.srand(seed)
    return [libc.rand() for _ in range(n)]
```

Se hai ricostruito la funzione che genera il segreto (es. `create_password`), compilala come **shared library** e chiamala via `ctypes` così riusi la **stessa libc** del binario:

```python
lib = ctypes.CDLL("./genpw.so")
lib.create_password.restype = ctypes.c_char_p   # altrimenti ctypes tronca il char*
def pw_for(seed):
    lib.srand(seed)             # srand della libc condivisa
    return lib.create_password()
```

## Challenge

- **supersecurelogin** (in [[pwntools#supersecurelogin (sUp3r_s3Cur3_l0g1n) · password da srand(time) riprodotta con ctypes|pwntools]]): la password admin è `create_password()` = 31× `rand()%94+32`, con `srand(time(NULL))`. Si riproduce con `ctypes` + brute della finestra di semi.
- Cfr. [[Signed e Unsigned (Integer Overflow)#progressivebar|progressivebar]] e [[pwntools#schoolofeconomic|lucky/schoolofeconomic]]: lì `rand()` è **non seminato** → valore fisso noto (caso degenere di questo).

## Collegamenti

- **Strumenti**: [[pwntools]]
- **Mappa**: [[MOC - CyberBootCamp]]
