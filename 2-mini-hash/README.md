# 2-mini-hash: MD5 Hash Cracker med Hashcat

Övning i hashvärden, lösenordsgenerering och lösenordsknäckning med
Python, MD5 och Hashcat.

## Password policy

Lösenorden i `my_passwords.txt` är genererade enligt denna policy:

- 10 st slumpmässiga lösenord
- 11 siffror [0-9] per lösenord
- Slumpkälla: Python-modulen `secrets` (kryptografiskt säker slump),
  inte `random` (förutsägbar, inte avsedd för säkerhetskritiskt bruk)

11 siffror räcker för att inte gå att slå upp direkt i en rainbow table
(t.ex. CrackStation), men är ändå knäckbart med en riktad mask-attack
i Hashcat inom rimlig tid på en VM med bara CPU.

## Filer

- `safe-hash.py` – genererar lösenorden och skriver ut deras MD5-hashar.
- `my_passwords.txt` – 10 st MD5-hashar, genererade av safe-hash.py.
- `crack-hash.sh` – kör Hashcat med en mask-attack mot en hashfil.

## Så kör du

    ./safe-hash.py > my_passwords.txt
    ./crack-hash.sh my_passwords.txt ?d?d?d?d?d?d?d?d?d?d?d


## Results

Successfully recovered all 10 generated MD5 password hashes using Hashcat.

### Hashcat Configuration

- **Hash mode:** MD5 (`-m 0`)
- **Attack mode:** Mask attack (`-a 3`)
- **Password format:** Numeric (11 digits)
- **Number of hashes:** 10

### Outcome

**10/10 hashes recovered successfully.**

All generated MD5 hashes were successfully cracked using Hashcat with a numeric mask attack.

This exercise demonstrates how numeric passwords can be recovered through brute-force attacks when their hashes are available.

### Screenshot
![Hashcat cracking results](./pwned.png)
