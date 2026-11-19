

while True:

    numar_produse = int(input("Introduceti numarul de produse: "))

    if numar_produse < 1 or numar_produse > 50:
        print("Eroare: Numar de produse invalid.")
        continue

    pret = float(input("Introduceti pretul comenzii: "))

    if pret <= 0:
        print("Eroare: Pretul trebuie să fie mai mare decat 0.")
        continue

    status_plata = input("Introduceti statusul platii (platit/neplatit/in asteptare): ").strip().lower()

    
    if status_plata == "platit":
        print(f"Numar de produse: {numar_produse}, pret: {pret}, status plata: {status_plata}.")
        break

    elif status_plata == "neplatit":
        print("Comanda nu este platită, nu poate fi procesata.")
        continue

    elif status_plata == "in asteptare":
        print("Comanda este in asteptare, va rugam sa asteptati confirmarea platii.")
        continue

    else:
        print("Eroare: Status de plata necunoscut.")
        continue
