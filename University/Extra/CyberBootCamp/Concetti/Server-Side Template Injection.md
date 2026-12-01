---
title: Server-Side Template Injection
tags:
  - cyberbootcamp
  - concetto
  - web-security
  - ssti
  - rce
---

# Server-Side Template Injection

> [!summary] In breve
> L'input dell'utente viene inserito nel **testo** del template invece che passato come dato: il template engine lo esegue, spesso fino all'RCE.

> [!info] Cos'è un template engine (e perché `{{7*7}}` è il test)
> Un template engine costruisce HTML unendo una parte fissa a dei dati: `{{ nome }}` è un **segnaposto** che il motore **valuta**. Dentro `{{ }}` non va solo una variabile, ma un'**espressione eseguita** sul server: `{{ 7*7 }}` → `49`. Da qui il test: se nella pagina compare `49`, il motore ha _eseguito_ l'input → c'è SSTI; se compare `{{ 7*7 }}` alla lettera, è trattato come testo → sicuro.
> - **Sicuro** — dato come argomento, template fisso: `render_template_string("Ciao {{ n }}", n=input)` → un eventuale `{{7*7}}` resta testo.
> - **Vulnerabile** — input concatenato nel template: `render_template_string("Ciao " + input)` → `{{7*7}}` viene eseguito.
> È lo stesso difetto di [[Path Traversal]] e injection: confine tra **dati** e **codice** non rispettato.

> [!note] La sintassi cambia col motore (così capisci quale c'è sotto)
> | Engine | Linguaggio | Test |
> |---|---|---|
> | Jinja2 | Python/Flask | `{{7*7}}` → 49 |
> | Twig | PHP | `{{7*7}}` → 49 |
> | Freemarker | Java | `${7*7}` → 49 |
> | ERB | Ruby | `<%= 7*7 %>` → 49 |

```php
$content = "<h3>Hi, $name!</h3>";      // vulnerabile: input nel template
$twig->createTemplate($content)->render();
// sicuro: template fisso "Hi, {{ name }}!" + ['name' => $name]
```

1. **Detection**: fuzzing con `${{<%[%'"}}%\` → errori, `500`.
2. **Identificazione**: `${7*7}`, `{{7*7}}`, poi `{{7*'7'}}` → `49` Twig, `7777777` Jinja2.
3. **Exploitation**:

| Engine | Payload                                                                          |
| ------ | -------------------------------------------------------------------------------- |
| Jinja2 | `{{ get_flashed_messages.__globals__.__builtins__.open("/etc/passwd").read() }}` |
| ERB    | `<%= IO.popen('ls').readlines() %>`                                              |
| Smarty | `` {php} echo `ls`; {/php} ``                                                    |

Payload: PayloadsAllTheThings.

> [!example] Usare il polyglot `${{<%[%'"}}%\` in una challenge (cosa vedi a schermo)
> **Dove**: in ogni campo che riflette o elabora il tuo input (ricerca, username, parametro URL, commento). **Mandi il polyglot** e guardi la risposta:
> - **Traceback col nome del motore** (es. `jinja2.exceptions.TemplateSyntaxError`) → SSTI _e_ motore confermati; tipico con debug attivo.
> - **`500 Internal Server Error`** generico → qualcosa ha provato a interpretarlo: SSTI probabile (debug spento).
> - **La stringa torna identica** come testo → quel campo non passa da un template engine.
>
> Funziona "su qualsiasi piattaforma" perché è un **poliglotta**: impacchetta la sintassi di più motori (`{{ }}`, `${ }`, `<% %>`, `[`, `%`, `'`, `"`, `\`), così almeno uno inizia a interpretarlo e la combinazione malformata genera un errore. È _detection_, non garanzia: "in most cases".
>
> **Conferma definitiva**: dopo l'errore manda `{{7*7}}` (o `${7*7}` / `<%= 7*7 %>` secondo il motore). Se compare **`49`**, il server _esegue_ codice → SSTI confermata. Prova il polyglot **prima** del `{{7*7}}`: copre tutti i motori in un colpo, mentre `{{7*7}}` da solo funziona solo con Jinja2/Twig.

> [!success] Difese
> - Passare l'input come **variabile**, mai concatenarlo nel testo del template.
> - Template **statici**, scritti dallo sviluppatore, non generati a runtime dall'input.
> - Se l'utente deve poter scegliere contenuto: **sandbox** del motore (Jinja2 `SandboxedEnvironment`), che blocca l'accesso agli attributi pericolosi (`__class__`, `__globals__`, …).

## Collegamenti

- **Concetti correlati**: [[Command Injection]] · [[Path Traversal]]
- **Mappa**: [[MOC - CyberBootCamp]]

> [!info] Approfondimento
> - [[01 - CB - Web Insecurity 1#Server-Side Template Injection (SSTI)|Lezione 1 — Server-Side Template Injection (SSTI)]]
> - [[01 - CB - Web Insecurity 1#A template (attackable™)|Lezione 1 — A template (attackable™)]]
> - [[01 - CB - Web Insecurity 1#Template injection: cheatsheet|Lezione 1 — Template injection: cheatsheet]]
> - [[01 - CB - Web Insecurity 1#Template injection: exploitation|Lezione 1 — Template injection: exploitation]]
