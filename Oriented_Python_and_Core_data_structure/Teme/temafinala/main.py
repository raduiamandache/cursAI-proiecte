"""Proiect final: sistem OOP pentru vanzari online.

Rulare pe Mac: python3 main.py
Optional pentru o achizitie / un produs nou introdus de la tastatura:
    python3 main.py --interactive
"""

from datetime import datetime
from sys import argv

from contract_employee import ContractEmployee
from freelancer import Freelancer
from product import Product
from standard_user import StandardUser
from user import User


def register_user(users, name, email, phone, address, password, standard=True):
    """Inregistrare: verificare e-mail, parola si unicitatea e-mailului."""
    try:
        if any(user.get_email() == email for user in users):
            raise ValueError("Adresa de e-mail este deja inregistrata.")
        if standard:
            user = StandardUser(name, email, phone, address)
        else:
            user = User(name, email, phone, address)
        if not user.check_email():
            raise ValueError("Adresa de e-mail nu este valida.")
        user.set_password(password)
        users.add(user)
        print(f"Inregistrare reusita: {user.name}")
        return user
    except (ValueError, TypeError) as eroare:
        print("Eroare la inregistrare:", eroare)
        return None


def add_new_product(products, name, price, quantity, description):
    """Adaugam un produs numai daca numele si toate valorile sunt valide."""
    try:
        if any(p.name.lower() == name.lower() for p in products):
            raise ValueError("Exista deja un produs cu acelasi nume.")
        product = Product(name, float(price), quantity, description)
        products.append(product)
        print(f"Produs adaugat: {product.name} | {product.get_price():.2f} lei")
        return product
    except (ValueError, TypeError, AttributeError) as eroare:
        print("Eroare la adaugarea produsului:", eroare)
        return None


def create_initial_products():
    """Tratam inclusiv pretul invalid in lista initiala, cf. feedbackului profesorului."""
    products = []
    data = [
        ("Laptop", 3500, 15, "Laptop pentru birou"),
        ("Mouse invalid", "100ab", 50, "Exemplu de pret introdus gresit"),
        ("Mouse", 75, 45, "Mouse optic"),
        ("Tastatura", 180, 25, "Tastatura mecanica"),
        ("Monitor", 900, 12, "Monitor 27 inch"),
        ("Casti", 200, 8, "Casti audio"),
    ]
    for name, price, quantity, description in data:
        # add_new_product are try-except, astfel nu cream obiectul invalid.
        add_new_product(products, name, price, quantity, description)
    return products


def buy_product(user, product, quantity):
    try:
        if not user.is_logged_in():
            raise ValueError("Utilizatorul trebuie sa se autentifice.")
        user.add_product(product, quantity)
        print(f"Achizitie: {user.name} a cumparat {quantity} x {product.name}")
        return True
    except (ValueError, TypeError) as eroare:
        print("Achizitia nu a reusit:", eroare)
        return False


def show_account(user):
    print("Contul utilizatorului:", user.display_info())
    for product, quantity in user.shopping_history.items():
        print(f"  - {product.name}: {quantity} bucati")
    if isinstance(user, StandardUser):
        print(f"  Reducere teoretica: {user.calculate_discount():.2f} lei")
        print(f"  Total dupa reducere: {user.total_after_discount():.2f} lei")


def optional_interactive(products, users):
    """Optional: profesorul poate testa cu propriile date, fara a schimba scriptul."""
    print("\n=== INTRODUCERE INTERACTIVA ===")
    try:
        name = input("Nume produs nou: ").strip()
        price = float(input("Pret produs: "))
        quantity = int(input("Cantitate: "))
        description = input("Descriere: ")
        add_new_product(products, name, price, quantity, description)
    except ValueError:
        print("Eroare: introduceti un pret numeric si o cantitate intreaga.")

    try:
        name = input("Nume utilizator nou: ").strip()
        email = input("Email utilizator: ").strip()
        phone = input("Telefon: ").strip()
        address = input("Adresa: ").strip()
        password = input("Parola demonstrativa: ")
        register_user(users, name, email, phone, address, password)
    except EOFError:
        print("Intrarea de la tastatura a fost intrerupta.")


def main():
    print("=== PROIECT FINAL OOP - SISTEM VANZARI ONLINE ===")

    # Construim lista initiala printr-un pas protejat cu try-except.
    # O intrare precum pret="100ab" este respinsa, iar programul continua.
    print("\n=== INCARCARE PRODUSE INITIALE ===")
    products = create_initial_products()

    # Cerinta: seturi de angajati si utilizatori
    employees = {
        ContractEmployee("Alex Johnson", "alex@firma.ro", 5000, "Bucuresti", "2027-12-31"),
        Freelancer("Maria Ionescu", "maria@firma.ro", 4000, "Cluj", 3),
    }
    users = set()

    print("\n=== INREGISTRARE UTILIZATORI ===")
    ana = register_user(users, "Ana Popescu", "ana@exemplu.ro", "0700000001", "Bucuresti", "demo123")
    radu = register_user(users, "Radu Test", "radu@exemplu.ro", "0700000002", "Bucuresti", "demo456")
    ioana = register_user(users, "Ioana Matei", "ioana@exemplu.ro", "0700000003", "Brasov", "demo789", standard=False)
    register_user(users, "Test Invalid", "fara-at", "0700", "Bucuresti", "demo000")

    print("\n=== AUTENTIFICARE ===")
    for user, parola in [(ana, "demo123"), (radu, "demo456"), (ioana, "demo789")]:
        print(user.name, "- login:", user.check_login(user.get_email(), parola))
    for employee in sorted(employees, key=lambda e: e.name):
        employee.set_password("parola-angajat")
        print(employee.name, "- login:", employee.check_login(employee.get_email(), "parola-angajat"))
    print("Parola gresita pentru Ana:", ana.check_login(ana.get_email(), "gresita"))
    print("Login corect pentru Ana:", ana.check_login(ana.get_email(), "demo123"))

    print("\n=== CUMPARATURI SI CONTURI ===")
    buy_product(ana, products[0], 3)  # 10500 lei
    buy_product(ana, products[1], 2)  # 150 lei
    buy_product(radu, products[3], 1) # 900 lei
    buy_product(radu, products[2], 1) # 180 lei
    buy_product(ioana, products[4], 1) # 200 lei
    buy_product(ioana, products[1], 1) # 75 lei
    buy_product(ana, products[4], 99)  # demonstram tratarea stocului insuficient

    for user in sorted(users, key=lambda u: u.name):
        show_account(user)

    print("\n=== PONTAJ ANGAJATI ===")
    for employee in sorted(employees, key=lambda e: e.name):
        if employee.name == "Alex Johnson":
            employee.checkin(datetime(2026, 11, 10, 9, 0))
            employee.checkout(datetime(2026, 11, 10, 17, 0))  # 8 ore
        else:
            employee.checkin(datetime(2026, 11, 10, 9, 0))
            employee.checkout(datetime(2026, 11, 10, 15, 0))  # 6 ore
            employee.checkin(datetime(2026, 11, 11, 8, 0))
            employee.checkout(datetime(2026, 11, 11, 12, 0))  # 4 ore
        print(employee.name, "-", employee.get_working_hours(), "ore")

    # Cautam angajatul cu cele mai multe ore folosind lambda.
    top_employee = max(employees, key=lambda e: e.get_working_hours())
    bonus = top_employee.award_bonus(50)
    print("Cele mai multe ore:", top_employee.name, "-", top_employee.get_working_hours())
    print(f"Bonus acordat (50% din salariu): {bonus:.2f} lei")
    print(f"Salariu de baza (neschimbat): {top_employee.get_salary():.2f} lei")
    print(f"Total de plata, cu bonus: {top_employee.get_total_payment():.2f} lei")

    print("\n=== ADAUGARE PRODUSE SI VALIDARE ===")
    add_new_product(products, "Camera web", 250, 18, "Camera Full HD")
    add_new_product(products, "Produs defect", -10, 5, "Pret invalid")
    add_new_product(products, "Produs imposibil", 40, -2, "Stoc invalid")
    add_new_product(products, "Laptop", 200, 2, "Nume duplicat")
    print("Produse disponibile:", len(products))
    for product in products:
        print(f"{product.name}: {product.get_price():.2f} lei, stoc {product.quantity}, "
              f"stoc peste 10: {product.check_quantity()}")

    print("\n=== POLIMORFISM - DISPLAY_INFO ===")
    for person in sorted(users.union(employees), key=lambda p: p.name):
        print(person.display_info())

    if "--interactive" in argv:
        optional_interactive(products, users)


if __name__ == "__main__":
    main()
