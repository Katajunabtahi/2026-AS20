#!/usr/bin/env python3
"""
vt_lookup.py - Slår upp en SHA-256-hash mot VirusTotals API v3.

Läser API-nyckeln från miljövariabeln VT_API_KEY (hårdkodas aldrig).
Tar emot en SHA-256-hash som kommandoradsargument, validerar formatet,
och skriver ut en sammanfattning av VirusTotals detektionsresultat.
"""

import os
import re
import sys
import requests

VT_API_URL = "https://www.virustotal.com/api/v3/files/{}"
SHA256_PATTERN = re.compile(r"^[a-fA-F0-9]{64}$")


def main():
    if len(sys.argv) != 2:
        print("Användning: python vt_lookup.py <SHA-256-hash>")
        sys.exit(1)

    file_hash = sys.argv[1]

    if not SHA256_PATTERN.match(file_hash):
        print(f"[!] '{file_hash}' ser inte ut som en giltig SHA-256-hash (ska vara 64 hex-tecken).")
        sys.exit(1)

    api_key = os.environ.get("VT_API_KEY")
    if not api_key:
        print("[!] Miljövariabeln VT_API_KEY är inte satt. Kör t.ex.:")
        print('    $env:VT_API_KEY = "din-nyckel"')
        sys.exit(1)

    headers = {"x-apikey": api_key}
    url = VT_API_URL.format(file_hash)

    try:
        response = requests.get(url, headers=headers, timeout=15)
    except requests.exceptions.RequestException as e:
        print(f"[!] Nätverksfel vid anrop till VirusTotal: {e}")
        sys.exit(1)

    if response.status_code == 200:
        data = response.json()
        attributes = data.get("data", {}).get("attributes", {})
        stats = attributes.get("last_analysis_stats", {})
        reputation = attributes.get("reputation", "okänd")
        names = attributes.get("names", [])

        print(f"[*] Hash: {file_hash}")
        print(f"[*] Kända filnamn: {', '.join(names[:3]) if names else 'inga kända namn'}")
        print(f"[*] Rykte (reputation): {reputation}")
        print("[*] Analysresultat (antal motorer per kategori):")
        for category, count in stats.items():
            print(f"      {category}: {count}")

        malicious = stats.get("malicious", 0)
        total = sum(stats.values()) if stats else 0
        if malicious > 0:
            print(f"[!!!] FLAGGAD SOM SKADLIG av {malicious}/{total} antivirusmotorer.")
        else:
            print("[OK] Ingen motor flaggade filen som skadlig.")

    elif response.status_code == 404:
        print(f"[*] Hashen {file_hash} finns inte i VirusTotals databas (okänd fil).")

    elif response.status_code == 401:
        print("[!] 401 Unauthorized - API-nyckeln är ogiltig eller saknas.")

    elif response.status_code == 429:
        print("[!] 429 Too Many Requests - du har nått gränsen för antal anrop. Vänta en stund och försök igen.")

    else:
        print(f"[!] Oväntat svar från VirusTotal: HTTP {response.status_code}")
        print(response.text[:300])


if __name__ == "__main__":
    main()
    