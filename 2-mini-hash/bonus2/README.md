# Bonus 2 – Ordlisteattack mot Kali Linux (yescrypt) med John the Ripper

## Metod

1. Slog ihop `/etc/passwd` och `/etc/shadow` med `unshadow` för att få ett
   format John the Ripper kan läsa:
2. John identifierade automatiskt hashformatet som **yescrypt**
   (`Cost 1 ... is 10 for all loaded hashes`, dvs. algoritm 10 = yescrypt
   i Johns egen lista).
3. Körde en ordlisteattack med rockyou.txt (14 344 392 lösenord).

## Resultat

En full körning mot hela rockyou.txt skulle enligt Johns egen
tidsuppskattning ta **~2 dygn** (ETA: 2026-12-24) vid en hastighet på
~85-145 lösenord/sekund. Det är orimligt långsamt jämfört med t.ex.
MD5, som vi kunde testa miljontals kombinationer per sekund med
Hashcat i tidigare övningar.

Testade istället de **50 000 mest använda lösenorden**
(`head -n 50000 rockyou.txt`), vilket tog ~6 minuter:
**0 av 1 lösenord knäckta.** Mitt Kali-lösenord finns inte bland de
50 000 vanligaste lösenorden.

## Slutsats

Den låga hastigheten (~100-145 p/s) beror på att yescrypt är ett
medvetet "långsamt" hashformat (hög beräkningskostnad, "cost 10"),
till skillnad från snabba format som MD5/SHA1. Det gör ordlist- och
brute force-attacker opraktiska i stor skala, vilket är precis
syftet med att Linux använder yescrypt för lösenordslagring istället
för äldre, snabbare format.
