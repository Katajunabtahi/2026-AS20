# Mina script från AS20

Ett Bash-script som samlar in systeminformation från ett Linux-system:
användare, operativsystem, hårdvara, nätverk och processer.

## Så kör du scriptet

    chmod +x script.sh
    ./script.sh

Resultatet skrivs både till terminalen och till outdata.txt.
Utdatafilen laddas inte upp till GitHub (se .gitignore), eftersom den
kan innehålla känslig systeminformation.

## Exempel

![Skärmdump](dump.png)

## Bonus 1: Kommandon från LinPEAS

Två kontroller i script.sh är hämtade från LinPEAS (PEASS-ng):
https://github.com/peass-ng/PEASS-ng/tree/master/linPEAS

1. **SUID-filer** (linpeas.sh, rad ca 23657):
   `find $ROOT_FOLDER -perm -4000 -type f ! -path "/dev/*" 2>/dev/null`
   Hittar filer som körs med ägarens rättigheter, ofta root. Felkonfigurerade eller
   sårbara SUID-filer kan användas för privilege escalation.
2. **Sudo-rättigheter** (linpeas.sh, rad ca 16293):
   `sudo -n -l 2>/dev/null`
   Visar vad användaren får köra med sudo utan lösenord. Farliga sudo-regler är en
   vanlig väg till root.

Commits i detta repo är signerade med en SSH-nyckel.
