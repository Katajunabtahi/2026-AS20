#!/usr/bin/env python3
"""
Safe Hash Generator
Genererar slumpmässiga 11-siffriga lösenord och skriver endast ut
deras MD5-hashar, en per rad. Använder 'secrets' i stället för
'random' för kryptografiskt säker slumpgenerering.
"""

import secrets
import hashlib

PWD_LGT = 11
NO_PASS = 10

def generate_random_number_string():
    """Genererar en slumpmässig sträng av siffror med kryptografiskt
    säker slump, med längd PWD_LGT."""
    return ''.join(secrets.choice("0123456789") for _ in range(PWD_LGT))

def md5_hash(text):
    """Returnerar MD5-hashen av en sträng, som hexadecimal text."""
    return hashlib.md5(text.encode()).hexdigest()

def main():
    for _ in range(NO_PASS):
        password = generate_random_number_string()
        print(md5_hash(password))

if __name__ == "__main__":
    main()
