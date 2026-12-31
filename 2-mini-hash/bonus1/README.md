# Bonus 1 – SSM Pin2: brute force av sexsiffrig PIN

## Syfte

Lösa SSM:s Pin2-utmaning genom att undersöka hur webbplatsen verifierar PIN-koden och därefter skriva ett Python-script som testar alla möjliga kombinationer.

## Metod

1. Undersökte webbplatsens JavaScript-kod (`func.js`) med webbläsarens Developer Tools.
2. Identifierade verifieringsalgoritmen: MD5 följt av SHA-1.
3. Konstaterade att PIN-koden består av exakt sex siffror.
4. Beräknade sökrymden till 1 000 000 möjliga kombinationer (`000000–999999`).
5. Skapade `solve_pin2.py` som testar kombinationerna mot målhashen tills en matchning hittas.

## Algoritm

För varje PIN-kod beräknas:

1. MD5 av PIN-koden.
2. SHA-1 av MD5-resultatets råa bytes.
3. Den resulterande hashen jämförs med målhashen.

Det är viktigt att SHA-1 beräknas på MD5-resultatets råa bytes och inte på dess hexadecimala textrepresentation.

## Så körs scriptet

```bash
cd 2-mini-hash/bonus1
python3 solve_pin2.py
```

Vid en träff skriver scriptet ut den hittade PIN-koden och avslutar med exitkod 0. Om ingen matchning hittas avslutas det med exitkod 1.

## Resultat

**Flagga:**

`cratectf{hashi_bashi_pumpkin_juice}`

## Filer

- `solve_pin2.py` – Python-script som genomför sökningen.
- `README.md` – dokumentation av metod, algoritm och resultat. 
