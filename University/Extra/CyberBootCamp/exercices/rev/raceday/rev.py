"""
Race Day — estrazione dell'array di struct `cars` da Race_day.

Layout ricostruito in IDA:

    struct cars {           // sizeof = 0x34 = 52
        char nome[40];      // +0x00
        int  speed;         // +0x28
        int  unknown;       // +0x2C  <- mai letto da main: sono i caratteri della flag
        int  km;            // +0x30
    };
    struct cars aAstonMartinDb5[30];   // @ 0x4020 (.data)

La flag si ottiene leggendo `unknown` in ordine di classifica (speed decrescente).
"""
import ctypes
import struct
import sys

BINARY = sys.argv[1] if len(sys.argv) > 1 else "Race_day"
ARRAY_VADDR = 0x4020   # indirizzo virtuale dell'array (quello che mostra IDA)
N_CARS = 30


class Car(ctypes.Structure):
    _fields_ = [
        ("nome",    ctypes.c_char * 40),
        ("speed",   ctypes.c_int32),
        ("unknown", ctypes.c_int32),
        ("km",      ctypes.c_int32),
    ]


assert ctypes.sizeof(Car) == 52, "il layout non coincide con sizeof(struct cars)"
ARRAY_SIZE = ctypes.sizeof(Car) * N_CARS   # 52 * 30 = 1560 byte


def read_vaddr(path, vaddr, size):
    """Legge `size` byte all'indirizzo virtuale `vaddr` del binario ELF."""
    try:
        # pwntools converte da sola indirizzo virtuale -> offset nel file
        from pwn import ELF, context
        context.log_level = "error"
        return ELF(path).read(vaddr, size)
    except ImportError:
        pass

    # Senza pwntools: cerco a mano la sezione che contiene vaddr.
    with open(path, "rb") as f:
        data = f.read()
    e_shoff, = struct.unpack_from("<Q", data, 0x28)          # inizio section header table
    e_shentsize, e_shnum = struct.unpack_from("<HH", data, 0x3A)
    for i in range(e_shnum):
        sh = struct.unpack_from("<IIQQQQIIQQ", data, e_shoff + i * e_shentsize)
        sh_addr, sh_offset, sh_size = sh[3], sh[4], sh[5]
        if sh_addr <= vaddr < sh_addr + sh_size:
            file_off = vaddr - sh_addr + sh_offset           # es. 0x4020 - 0x4000 + 0x3000
            return data[file_off:file_off + size]
    raise ValueError(f"indirizzo {vaddr:#x} non trovato in nessuna sezione")


def main():
    raw = read_vaddr(BINARY, ARRAY_VADDR, ARRAY_SIZE)
    cars = (Car * N_CARS).from_buffer_copy(raw)   # "cast" dei byte ad array di struct

    print(f"{'#':>2}  {'indirizzo':9}  {'nome':38}  {'speed':>5}  {'unk':>4}  chr  {'km':>8}")
    for i, c in enumerate(cars):
        addr = ARRAY_VADDR + i * ctypes.sizeof(Car)
        nome = c.nome.decode(errors="replace")
        print(f"{i:2}  {addr:#9x}  {nome:38}  {c.speed:5}  {c.unknown:4}  {chr(c.unknown)!r:4} {c.km:8}")

    in_memory = "".join(chr(c.unknown) for c in cars)
    ranking = sorted(cars, key=lambda c: c.speed, reverse=True)
    flag = "".join(chr(c.unknown) for c in ranking)

    print(f"\nOrdine in memoria : {in_memory}")
    print(f"Ordine per speed  : {flag}")


if __name__ == "__main__":
    main()
