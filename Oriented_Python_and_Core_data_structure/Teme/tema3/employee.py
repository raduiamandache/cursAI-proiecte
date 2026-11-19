# Clasa pentru angajatii companiei
class Employee:
    def __init__(self, name, email, salary, address):
        self.name = name
        self.email = email
        self.salary = float(salary)
        self.address = address

    def check_email(self):
        return "@" in self.email

    def increase_salary(self, percentage):
        # De exemplu, 10 inseamna o crestere de 10%
        self.salary += self.salary * percentage / 100
