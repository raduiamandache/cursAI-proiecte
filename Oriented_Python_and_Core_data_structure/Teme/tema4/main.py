from person import Person
from product import Product
from employee import Employee
from user import User


# 1. Date de intrare. Un pret invalid este lasat intentionat pentru test.
product_data = [
    ("Laptop", 3500, 8, "Laptop pentru birou"),
    ("Mouse invalid", "100ab", 40, "Exemplu de pret gresit"),
    ("Mouse", 80, 40, "Mouse wireless"),
    ("Tastatura", 150, 12, "Tastatura mecanica"),
    ("Monitor", 900, 6, "Monitor 27 inch"),
    ("Casti", 220, 20, "Casti audio")
]

products = []
for name, price, quantity, description in product_data:
    try:
        product = Product(name, price, quantity, description)
    except (ValueError, TypeError) as error:
        print("Produs ignorat:", name, "-", error)
    else:
        products.append(product)

products_by_name = {product.name: product for product in products}
print("Produse valide create:", len(products))

# 2. Minimum doi angajati.
employees = [
    Employee("Alex Popescu", "alex@firma.ro", 4500, "Bucuresti"),
    Employee("Maria Ionescu", "maria@firma.ro", 5200, "Cluj")
]

# 3. Minimum trei utilizatori; username este e-mailul pentru Person.
users = [
    User("Ana Marin", "ana@email.ro", "0711111111", "Brasov"),
    User("Dan Pavel", "dan@email.ro", "0722222222", "Iasi"),
    User("Ioana Radu", "ioana@email.ro", "0733333333", "Sibiu")
]

print("\n=== PRODUSE ===")
for product in products:
    print(product.name, "-", product.get_price(), "lei; stoc:", product.quantity,
          "; suficient:", product.check_quantity())

# 4. Adaugam produse dupa nume; sarim peste produse invalide.
shopping_plan = [
    (users[0], ["Laptop", "Mouse"]),
    (users[1], ["Tastatura", "Monitor"]),
    (users[2], ["Casti"])
]
for user, product_names in shopping_plan:
    for name in product_names:
        if name in products_by_name:
            user.add_product(products_by_name[name])
        else:
            print("Nu se poate adauga produsul invalid/inexistent:", name)

print("\n=== UTILIZATORI SI TOTALURI ===")
for user in users:
    print(user.display_info())
    for product in user.shopping_history:
        print(" -", product.name, product.get_price(), "x", product.quantity)
    print("Total cheltuit (formula profesorului):", f"{user.total_spent():.2f}", "lei")

print("\n=== ANGAJATI ===")
for employee in employees:
    print(employee.display_info())

# Polimorfism: acelasi nume de metoda, rezultat diferit.
print("\n=== POLIMORFISM display_info ===")
people = [employees[0], users[0], employees[1], users[1]]
for person in people:
    print(person.display_info())

# Incapsulare: acces controlat cu getter si setter.
print("\n=== INCAPSULARE ===")
if "Laptop" in products_by_name:
    laptop = products_by_name["Laptop"]
    print("Pret initial Laptop:", laptop.get_price())
    laptop.set_price(3400)
    print("Pret actualizat Laptop:", laptop.get_price())
    print("Descriere:", laptop.get_description())
    laptop.set_description("Laptop pentru birou - promotie")
    print("Descriere actualizata:", laptop.get_description())
else:
    print("Nu putem actualiza Laptop: produsul nu exista sau este invalid.")

print("Salariu initial Alex:", employees[0].get_salary())
employees[0].set_salary(4700)
print("Salariu dupa setter:", employees[0].get_salary())
employees[0].increase_salary(10)
print("Salariu dupa majorare 10%:", employees[0].get_salary())

print("Email valid:", users[0].check_email())
users[0].set_email("ana.nou@email.ro")
print("Email actualizat:", users[0].get_email())
print("Adresa initiala:", users[0].get_address())
users[0].set_address("Bucuresti")
print("Adresa noua:", users[0].get_address())
print("Telefon initial:", users[0].get_phone())
users[0].set_phone("0744444444")
print("Telefon nou:", users[0].get_phone())

try:
    Person("Test", "test@email.ro", "Bucuresti")
except TypeError:
    print("Clasa abstracta Person nu poate fi instantiata direct.")


