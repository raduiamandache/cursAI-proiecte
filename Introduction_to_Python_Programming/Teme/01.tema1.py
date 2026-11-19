##Introducerea numarului de clienti pentru fiecare zi

luni = int(input("Introdu numarul de clienti pentru luni (230): "))
marti = int(input("Introdu numarul de clienti pentru marti (200): "))
miercuri = int(input("Introdu numarul de clienti pentru miercuri (310): "))
joi = int(input("Introdu numarul de clienti pentru joi (290): "))
vineri = int(input("Introdu numarul de clienti pentru vineri (400): "))
sambata = int(input("Introdu numarul de clienti pentru sambata (150): "))
duminica = int(input("Introdu numarul de clienti pentru duminica (180): "))

##Calcularea numarului total de clienti
total_saptamana = luni + marti + miercuri + joi + vineri + sambata + duminica

##Calcularea clientilor din zilele lucratoare
total_zile_lucratoare = luni + marti + miercuri + joi + vineri

##Calcularea clientilor din weekend
total_weekend = sambata + duminica

##Verificam daca duminica au fost mai multi clienti decat sambata
duminica_mai_multi = duminica > sambata

##Verificam daca in zilele lucratoare au fost mai multi clienti decat in weekend
zile_lucratoare_mai_multi = total_zile_lucratoare > total_weekend

##Verificam daca saptamana a fost una de succes
saptamana_succes = total_saptamana > 1000 or total_weekend > 500

##Afisarea rezultatelor
print(f"Numarul total de clienti din aceasta saptamana este: {total_saptamana}")
print(f"Numarul total de clienti din zilele lucratoare este: {total_zile_lucratoare}")
print(f"Numarul total de clienti din weekend este: {total_weekend}")
print(f"Duminica au fost mai multi clienti decat sambata: {duminica_mai_multi}")
print(f"In zilele lucratoare au fost mai multi clienti decat in weekend: {zile_lucratoare_mai_multi}")
print(f"Saptamana a fost una de succes: {saptamana_succes}")