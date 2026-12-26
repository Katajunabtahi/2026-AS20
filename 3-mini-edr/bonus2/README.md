# Bonus 2 – GitHub Actions CI Pipeline

## Beskrivning

`.github/workflows/malware-scan.yml` kör en ClamAV-baserad malware-skanning
av hela repositoryt vid varje push och Pull Request mot `main`. Ett
branch ruleset på `main` kräver att en Pull Request öppnas före merge,
och att statuskontrollen "ClamAV Scan" passerar innan merge-knappen
blir tillgänglig.

## Verifiering

En testgren (`test/malware-scan`) skapades med en fil innehållande
EICAR-teststrängen:

1. **Med EICAR-fil i repot:** Pipelinen misslyckades
   (`Eicar-Test-Signature FOUND`, `Infected files: 1`, exit code 1),
   och GitHub blockerade "Merge pull request"-knappen enligt ruleset-reglerna.
2. **Efter borttagning av testfilen:** Pipelinen passerade
   (`Malware Scan / ClamAV Scan Successful`), och merge-knappen blev
   tillgänglig igen.

Detta bekräftar att CI-pipelinen fångar skadlig kod innan den kan nå
`main`-grenen, enligt "shift left"-principen inom DevSecOps.