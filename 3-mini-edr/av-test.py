import platform

system = platform.system()

if system == "Windows":
    print("Windows upptäckt. Scriptet fortsätter..")
elif system == "Linux":
    print("Linux upptäckt. Detta script är avsett för Windows.")
    exit()
elif system == "Darwin":
    print("macOS upptäckt. Detta script är avsett för Windows.")
    exit()
else:
    print(f"Okänt operativsystem ({system}). Detta script är avsett för Windows. Avbryter körning.")
    exit()
import platform
import hashlib
# Skriv AV test signaturen baserad på EICAR-testfil, innehållet är helt ofarligt och kommer inte att skada systemet.
# Använd raw string (r"...") så att \P bevaras exakt byte för byte
eicar_str = r"X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"

# Beräkna SHA-256 IOC och skriv ut en klickbar länk till VirusTotal
sha256_hash = hashlib.sha256(eicar_str.encode("utf-8")).hexdigest()
print(f"[*] EICAR SHA-256 : {sha256_hash}")
print(f"[*] VirusTotal : https://www.virustotal.com/gui/file/{sha256_hash}")
import os
import time

# Skapa sökväg till skrivbordet, oavsett vilket användarkonto scriptet körs under
filnamn = os.path.join(os.path.expanduser("~"), "Desktop", "AV-TEST-NOT-DANGEROUS.txt")

with open(filnamn, "w") as f:
    f.write(eicar_str)
print(f"[*] Skrev testfil till: {filnamn}")

time.sleep(3)  # Väntar några sekunder på AV/EDR-respons

try:
    with open(filnamn, "r") as f:
        fil_innehall = f.read()
    if fil_innehall == eicar_str:
        print("[OK] Filen finns kvar och innehållet matchar EICAR-signaturen.")
        print("[---] Ingen detektion verkar ha skett (eller AV har inte reagerat ännu).")
except Exception as e:
    print("[!!!] Filen kunde inte läsas!")
    print("[!!!] AV har tagit bort/karantänat filen.")
    print("[---] Din AV/EDR-lösning är helt fungerande och skyddar mot kända virus-signaturer.")