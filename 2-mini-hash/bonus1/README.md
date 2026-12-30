## Flagga 
cratectf{hashi_bashi_pumpkin_juice} 

# Bonus 1 – SSM-utmaningen Pin2

Sidans JavaScript visade att PIN-koden kontrolleras som SHA1(MD5(pin)),
där MD5-resultatet används som råa bytes. Variabelnamnen i koden var
omkastade. Eftersom PIN-koden har 6 siffror finns bara en miljon
kombinationer, så `solve_pin2.py` testar alla tills hashen matchar.

Kör med: `python3 solve_pin2.py`
