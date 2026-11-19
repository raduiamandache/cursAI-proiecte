from person import Person


class Employee(Person):
    def __init__(self, name, email, salary, address):
        super().__init__(name, email, address)
        self.__salary = 0.0
        self.set_salary(salary)

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        salary = float(salary)
        if salary < 0:
            raise ValueError("Salariul nu poate fi negativ.")
        self.__salary = salary

    def increase_salary(self, percentage):
        percentage = float(percentage)
        if percentage < 0:
            raise ValueError("Procentul de majorare nu poate fi negativ.")
        self.__salary += self.__salary * percentage / 100

    def display_info(self):
        return f"Angajat: {self.name}, email: {self.get_email()}, salariu: {self.get_salary():.2f} lei"
