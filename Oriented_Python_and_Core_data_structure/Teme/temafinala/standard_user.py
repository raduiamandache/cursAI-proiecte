from user import User


class StandardUser(User):
    def get_discount_percentage(self):
        # Peste 10000 => 10%; la 10000 inclusiv => 5%.
        if self.total_spent() > 10000:
            return 10
        return 5

    def calculate_discount(self):
        return self.total_spent() * self.get_discount_percentage() / 100

    def total_after_discount(self):
        return self.total_spent() - self.calculate_discount()

    def display_info(self):
        return (super().display_info() +
                f" | reducere: {self.get_discount_percentage()}%")
