# AS20 – Applied Script

Övningar från kursen Applied Script, Cybersäkerhetsutbildningen.

## Övningar

- [`1-mini-linux/`](1-mini-linux/) – Bash-script som samlar in
  systeminformation (användare, hårdvara, nätverk m.m.) och innehåller
  även en SUID- och sudo-kontroll inspirerad av LinPEAS.
- [`2-mini-hash/`](2-mini-hash/) – Python- och Bash-script för att
  generera och knäcka MD5-hashar med Hashcat, samt undersöka
  begränsningarna hos rainbow tables.
- [`3-mini-edr/`](3-mini-edr/) – testar Windows Defenders
  detektion av EICAR-testsignaturen och verifierar händelser
  i Defender-loggen.

## Bonusuppgifter

- Övning 1: SUID- och sudo-kontroll från LinPEAS samt signerade commits med SSH-nyckel.
- Övning 2: SSM-utmaningen Pin2 och ordlisteattack mot yescrypt med John the Ripper.
- Övning 3: Hash-uppslag mot VirusTotals API och CI-pipeline med ClamAV i GitHub Actions.
Se README.md i respektive mapp för detaljer, password policy och
instruktioner för hur skripten körs.
