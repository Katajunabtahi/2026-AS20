# Övning 3 – AV/EDR malware test i Windows-miljö

## Beskrivning

Testar hur Windows Defender reagerar på en känd, ofarlig EICAR-testsignatur.
`av-test.py` kontrollerar operativsystem, beräknar SHA-256-hashen av EICAR-strängen,
skriver den till en fil på skrivbordet, och verifierar om filen finns kvar efter
en kort fördröjning. `get-telemetry.ps1` läser Windows Defenders egen loggbok
(Event ID 1116 & 1117) för att bekräfta detektionen.

## Hur man kör scripten

```powershell
python av-test.py
.\get-telemetry.ps1
```

(Kräver att `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned`
körts en gång, eftersom PowerShell annars blockerar lokala script som standard.)

## Resultat

- **Hotnamn:** `Virus:DOS/EICAR_Test_File`
- **Åtgärd:** Karantän (filen togs bort automatiskt vid manuell skanning)
- **Event ID 1116** (22:29:21): Upptäckt
- **Event ID 1117** (22:29:47): Åtgärd vidtagen

Realtidsskyddet reagerade inte direkt vid filskrivning, men en manuellt
initierad skanning (`Start-MpScan -ScanType CustomScan`) upptäckte och
karantänsatte filen omedelbart, vilket bekräftar att Windows Defenders
signaturdatabas känner igen EICAR-testfilen korrekt.

Se skärmdumpar: ![dump](dump.png) ![dump2](dump2.png)