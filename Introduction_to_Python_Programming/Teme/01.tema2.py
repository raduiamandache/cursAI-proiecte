
##Tema2 - Analiza avansata si filtrarea numarului de clienti saptamanal

clienti_luni = int(input("Introdu numarul de clienti pentru luni: "))
clienti_marti = int(input("Introdu numarul de clienti pentru marti: "))
clienti_miercuri = int(input("Introdu numarul de clienti pentru miercuri: "))
clienti_joi = int(input("Introdu numarul de clienti pentru joi: "))
clienti_vineri = int(input("Introdu numarul de clienti pentru vineri: "))
clienti_sambata = int(input("Introdu numarul de clienti pentru sambata: "))
clienti_duminica = int(input("Introdu numarul de clienti pentru duminica: "))


total_saptamana = (clienti_luni + clienti_marti + clienti_miercuri +
                   clienti_joi + clienti_vineri + clienti_sambata +
                   clienti_duminica)


total_zile_lucratoare = (clienti_luni + clienti_marti + clienti_miercuri +
                        clienti_joi + clienti_vineri)


total_weekend = clienti_sambata + clienti_duminica


print("Duminica a fost o zi de vanzari mai buna decat sambata." 
      if clienti_duminica > clienti_sambata 
      else "Sambata a fost o zi de vanzari mai buna decat duminica.")


if total_zile_lucratoare > total_weekend:
    print("Zilele lucratoare au avut mai multi clienti decat weekendul.")
else:
    print("Weekendul a avut cel putin la fel de multi clienti ca zilele lucratoare.")


if clienti_sambata > 100 and clienti_duminica > 100:
    print("Ambele zile de weekend au avut mai mult de 100 de clienti.")
elif (clienti_sambata > 100 and clienti_duminica <= 100) or (clienti_sambata <= 100 and clienti_duminica > 100):
    print("Doar o zi de weekend a avut mai mult de 100 de clienti.")
else:
    print("Nici o zi de weekend nu a avut mai mult de 100 de clienti.")


print("\n--- REZULTATELE SAPTAMANII ---")
print(f"Numarul total de clienti pentru intreaga saptamana: {total_saptamana}")
print(f"Numarul total de clienti pentru zilele lucratoare: {total_zile_lucratoare}")
print(f"Numarul total de clienti pentru weekend: {total_weekend}")
