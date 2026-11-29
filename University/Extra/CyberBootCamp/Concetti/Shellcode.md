---
title: Shellcode
tags:
  - cyberbootcamp
  - concetto
  - pwn
  - shellcode
---

# Shellcode

> [!summary] In breve
> Sequenza di istruzioni in **codice macchina** iniettata e fatta eseguire dal processo. L'obiettivo classico è `execve("/bin/sh",0,0)` (una shell). pwntools: `shellcraft.amd64.linux.sh()` + `asm()`.

```asm
mov rax, 59          ; execve
mov rdi, "/bin/sh\0"
mov rsi, 0           ; argv
mov rdx, 0           ; envp
syscall
```
- Codice casuale → **SIG_ILL**; servono istruzioni **legali**.
- Iniettato di solito sullo stack ([[Ret2Stack]]); bloccato da [[NX]] (va bene solo se lo stack è `RWE`).
- `context.arch='amd64'; asm(shellcraft.amd64.linux.sh())`.
- **La stringa `/bin/sh` non va cercata da nessuna parte**: la si costruisce a runtime sullo stack (`push "/bin//sh"`, 8 byte, poi `mov rdi, rsp`), così `rdi` punta ad essa senza conoscere un indirizzo. Diverso dal ROP, dove invece serve una stringa già presente a indirizzo fisso (`exe.search`).
- Per saltarci dentro serve l'**indirizzo** dove atterra lo shellcode: un leak (se è sullo stack, randomizzato dall'ASLR anche con No PIE) o un gadget `jmp rsp`/`call rsp`.

## Collegamenti

- **Concetti correlati**: [[Ret2Stack]] · [[NX]] · [[pwntools]] · [[pwn-asm]]
- **Challenge**: [[pwntools#youtubecast (youtube_cast) · ret2shellcode su stack eseguibile con leak `%llu`|youtubecast]] (ret2shellcode con leak dell'indirizzo di stack)
- **Mappa**: [[MOC - CyberBootCamp]]

> [!info] Approfondimento
> - [[05 - CB - Binary Exploitation 2#Ret2Stack: eseguire codice proprio|Lezione 5 — Ret2Stack: eseguire codice proprio]]
> - [[05 - CB - Binary Exploitation 2#Quale codice? La reverse shell|Lezione 5 — Quale codice? La reverse shell]]
