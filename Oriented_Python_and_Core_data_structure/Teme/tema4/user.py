from person import Person


class User(Person):
    # In Tema 4, Person cere email. Conform cerintei, username
    # este utilizat ca adresa de email la initializarea parintelui.
    def __init__(self, name, username, phone, address):
        super().__init__(name, username, address)
        self.username = username
        self.phone = phone
        self.shopping_history = []

    def get_phone(self):
        return self.phone

    def set_phone(self, phone):
        self.phone = phone

    def add_product(self, product):
        self.shopping_history.append(product)

    def total_spent(self):
        # Aplicam aceeasi formula indicata de profesor la Tema 3.
        # Pretul este privat in Product, deci folosim get_price().
        total = 0
        for product in self.shopping_history:
            total += product.get_price() * product.quantity
        return total

    def display_info(self):
        return f"Utilizator: {self.name}, email: {self.get_email()}, telefon: {self.phone}"
