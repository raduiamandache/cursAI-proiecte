# Clasa pentru clientii magazinului
class User:
    def __init__(self, name, username, phone, address, email=""):
        self.name = name
        self.username = username
        self.phone = phone
        self.address = address
        self.email = email
        self.shopping_history = []

    def check_email(self):
              # Parametrul email este optional pentru a pastra si apelul cu 4 argumente.
        return "@" in self.email

    def add_product(self, product):
        self.shopping_history.append(product)

    def total_spent(self):
        # Un produs din istoric reprezinta o bucata cumparata.
        total = 0
        for product in self.shopping_history:
            total += product.price
        return total
