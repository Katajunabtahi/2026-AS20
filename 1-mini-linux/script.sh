#!/bin/bash
# script.sh - Samlar in grundläggande systeminformation
# Författare: Katajun Abtahi
# Kurs: Applied Script (AS20)

# Spara resultatet i en fil (blockeras av .gitignore eftersom den slutar på .txt)
UT="outdata.txt"

echo "===== SYSTEMINFORMATION $(date) =====" | tee "$UT"

echo ""                       | tee -a "$UT"
echo "--- 1. Användare ---"   | tee -a "$UT"
whoami                        | tee -a "$UT"

echo "--- 2. Hostname ---"    | tee -a "$UT"
hostname                      | tee -a "$UT"

echo "--- 3. Operativsystem ---" | tee -a "$UT"
uname -a                      | tee -a "$UT"

echo "--- 4. Uptime ---"      | tee -a "$UT"
uptime -p                     | tee -a "$UT"

echo "--- 5. CPU ---"         | tee -a "$UT"
lscpu | grep "Model name"     | tee -a "$UT"

echo "--- 6. Minne ---"       | tee -a "$UT"
free -h                       | tee -a "$UT"

echo "--- 7. Diskanvändning ---" | tee -a "$UT"
df -h /                       | tee -a "$UT"

echo "--- 8. IP-adresser ---" | tee -a "$UT"
ip -brief address             | tee -a "$UT"

echo "--- 9. Lyssnande portar ---" | tee -a "$UT"
ss -tuln                      | tee -a "$UT"

echo "--- 10. Inloggade användare ---" | tee -a "$UT"
who                           | tee -a "$UT"

echo "--- 11. Antal processer ---" | tee -a "$UT"
ps aux | wc -l                | tee -a "$UT"

# ---------------------------------------------------------------
# Säkerhetskontroller inspirerade av LinPEAS (PEASS-ng)
# Källa: https://github.com/peass-ng/PEASS-ng/tree/master/linPEAS
# ---------------------------------------------------------------

# 12. SUID-filer (filer som körs med ägarens rättigheter, ofta root)
# Hämtat från linpeas.sh, rad ca 23657:
#   suids_files=$(find $ROOT_FOLDER -perm -4000 -type f ! -path "/dev/*" 2>/dev/null)
# Min version använder / som sökväg i stället för variabeln $ROOT_FOLDER.
echo "--- 12. SUID-filer (LinPEAS) ---" | tee -a "$UT"
find / -perm -4000 -type f ! -path "/dev/*" 2>/dev/null | tee -a "$UT"

# 13. Sudo-rättigheter för nuvarande användare
# Hämtat från linpeas.sh, rad ca 16293:
#   sudo_l_output=$(sudo -n -l 2>/dev/null)
# -n gör att sudo aldrig frågar efter lösenord, så scriptet hänger sig inte.
echo "--- 13. Sudo-rättigheter (LinPEAS) ---" | tee -a "$UT"
if ! sudo -n -l 2>/dev/null | tee -a "$UT" | grep -q .; then
    echo "Inga sudo-rättigheter utan lösenord" | tee -a "$UT"
fi

echo ""
echo "Klart! Resultatet sparades i $UT"
