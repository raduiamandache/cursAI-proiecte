## Numarul de clienti pentru fiecare zi a saptamanii

luni = 230
print(f"Luni = {luni}")

marti = 200
print(f"Marti = {marti}")

miercuri = 310
print(f"Miercuri = {miercuri}")

joi = 290
print(f"Joi = {joi}")

vineri = 400
print(f"Vineri = {vineri}")

sambata = 150
print(f"Sambata = {sambata}")

duminica = 180
print(f"Duminica = {duminica}")


## Calcularea numarului total de clienti pentru intreaga saptamana
total_saptamana = luni + marti + miercuri + joi + vineri + sambata + duminica

## Calcularea numarului total de clienti pentru zilele lucratoare
total_zile_lucratoare = luni + marti + miercuri + joi + vineri

## Calcularea numarului total de clienti pentru weekend
total_weekend = sambata + duminica

## Verificam daca duminica au fost mai multi clienti decat sambata
duminica_mai_multi = duminica > sambata

## Verificam daca numarul de clienti din zilele lucratoare
## este mai mare decat numarul de clienti din weekend
zile_lucratoare_mai_multi = total_zile_lucratoare > total_weekend

## Verificam daca saptamana a fost una de succes
saptamana_succes = total_saptamana > 1000 or total_weekend > 500


## Afisarea rezultatelor
print(f"Numarul total de clienti din aceasta saptamana este: {total_saptamana}")
print(f"Numarul total de clienti din zilele lucratoare este: {total_zile_lucratoare}")
print(f"Numarul total de clienti din weekend este: {total_weekend}")
print(f"Duminica au fost mai multi clienti decat sambata: {duminica_mai_multi}")
print(f"In zilele lucratoare au fost mai multi clienti decat in weekend: {zile_lucratoare_mai_multi}")
print(f"Saptamana a fost una de succes: {saptamana_succes}")