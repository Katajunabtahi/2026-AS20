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

echo ""
echo "Klart! Resultatet sparades i $UT"

