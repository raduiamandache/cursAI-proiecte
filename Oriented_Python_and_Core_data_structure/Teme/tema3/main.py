from product import Product
from employee import Employee
from user import User


# 1. Cream cinci produse
products = [
    Product("Laptop", 3500, 8, "Laptop pentru birou"),
    Product("Mouse", 100, 50, "Mouse wireless"),
    Product("Keyboard", 250, 15, "Tastatura mecanica"),
    Product("Monitor", 900, 6, "Monitor de 27 inch"),
    Product("USB cable", 30, 100, "Cablu USB-C")
]

# 2. Cream doi angajati
employees = [
    Employee("Ana Popescu", "ana@magazin.ro", 4000, "Bucuresti"),
    Employee("Mihai Ionescu", "mihai.magazin.ro", 4500, "Brasov")
]

# 3. Cream trei utilizatori
users = [
    User("Alex Marin", "alexm", "0711111111", "Bucuresti", "alex@email.ro"),
    User("Ioana Radu", "ioanar", "0722222222", "Cluj", "ioana.email.ro"),
    User("Dan Georgescu", "dang", "0733333333", "Iasi")
]

# 4. Demonstram metodele Product
print("=== PRODUSE ===")
for product in products:
    print(product.name, "| Pret:", product.price,
          "| Stoc:", product.quantity,
          "| Descriere:", product.description,
          "| Stoc suficient:", product.check_quantity())

# 5. Demonstram metodele Employee
print("\n=== ANGAJATI ===")
for employee in employees:
    print(employee.name, "| Email valid conform cerintei:", employee.check_email())

print("\nMarire salariu cu 10% pentru", employees[0].name)
print("Salariul initial:", employees[0].salary)
employees[0].increase_salary(10)
print("Salariul dupa marire:", employees[0].salary)

# 6. Demonstram metodele User
users[0].add_product(products[0])
users[0].add_product(products[1])
users[1].add_product(products[2])
users[1].add_product(products[4])
users[2].add_product(products[3])

print("\n=== UTILIZATORI ===")
for user in users:
    print("Client:", user.name, "| Username:", user.username,
          "| Telefon:", user.phone, "| Adresa:", user.address)
    print("Email valid conform cerintei:", user.check_email())
    print("Produse cumparate:")
    for product in user.shopping_history:
        print(" -", product.name, "-", product.price, "lei")
    print("Total cheltuit:", user.total_spent(), "lei\n")
