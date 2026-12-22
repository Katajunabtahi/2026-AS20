#!/usr/bin/env python3
"""
solve_pin2.py - Löser SSM Pin2-utmaningen (sakerhetssm.se/challenges/pin2)

Algoritm (hittad genom att läsa func.js i webbläsarens DevTools):
    verifyPin(pin) = SHA1( MD5(pin) )
Observera att variabelnamnen i sidans egen kod är omkastade
("sha1" = CryptoJS.MD5, "md5" = CryptoJS.SHA1), vilket gjorde
algoritmen svårare att läsa av direkt.

PIN-koden är exakt 6 siffror (sidan validerar vid input.length >= 6),
vilket ger en sökrymd på 10^6 = 1 000 000 kombinationer.

Facit-hashen hämtas från sidans källkod (var correctHash = "...").
Scriptet testar alla möjliga PIN-koder tills det hittar en match,
utan att själva PIN-koden finns hårdkodad någonstans i scriptet.
"""

import hashlib
import sys

TARGET_HASH = "724fbb027396e86ab68c116ad40fb9b6ebba09fb"
PIN_LENGTH = 6

def verify(pin: str) -> str:
    md5_digest = hashlib.md5(pin.encode()).digest()  # råa bytes, inte hex
    return hashlib.sha1(md5_digest).hexdigest()

def main():
    for i in range(10 ** PIN_LENGTH):
        pin = f"{i:0{PIN_LENGTH}d}"
        if verify(pin) == TARGET_HASH:
            print(f"Hittade PIN-koden: {pin}")
            sys.exit(0)
    print("Ingen matchning hittades i hela sökrymden.")
    sys.exit(1)

if __name__ == "__main__":
    main()
