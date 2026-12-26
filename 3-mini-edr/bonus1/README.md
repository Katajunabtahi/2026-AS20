# Bonus 1 – VirusTotal Hash Lookup med Python & API

## Beskrivning

`vt_lookup.py` tar emot en SHA-256-hash som kommandoradsargument, validerar
att den har rätt format (64 hexadecimala tecken), och frågar VirusTotals
API v3 om hashen är känd som skadlig. Resultatet presenteras med antal
antivirusmotorer som flaggat filen, kända filnamn och ett sammanfattande
verdikt.

API-nyckeln läses från miljövariabeln `VT_API_KEY` och hårdkodas aldrig
i koden, för att undvika att den av misstag committas till GitHub.

## Hur man kör scriptet

```powershell
$env:VT_API_KEY = "din-virustotal-api-nyckel"
python vt_lookup.py <SHA-256-hash>
```

## Testresultat

**Känd skadlig fil (EICAR-testsignaturen):**

python vt_lookup.py 275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f

→ Flaggad som skadlig av 66/74 antivirusmotorer. Kända filnamn:
`eicar.com, eicar.com-9357, eicar.com-4910`

**Okänd hash (404-hantering):**

python vt_lookup.py 310d1daa6a30244422837110dbd46e40c1ac107bd10116b1892dc1fd0bdbcdb0

→ "Hashen finns inte i VirusTotals databas (okänd fil)."

## Statuskoder som hanteras

- **200** – Hash hittades, sammanfattning av detektioner visas
- **404** – Hash finns inte i VirusTotals databas
- **401** – Ogiltig/saknad API-nyckel
- **429** – Rate limit nått (gratisnivån tillåter max 4 anrop/min, 500/dygn)
