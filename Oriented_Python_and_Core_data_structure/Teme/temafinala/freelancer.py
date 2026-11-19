from employee import Employee


class Freelancer(Employee):
    def __init__(self, name, email, salary, address, number_of_projects):
        super().__init__(name, email, salary, address)
        if isinstance(number_of_projects, bool) or not isinstance(number_of_projects, int):
            raise ValueError("Numarul de proiecte trebuie sa fie intreg.")
        if number_of_projects < 0:
            raise ValueError("Numarul de proiecte nu poate fi negativ.")
        self.number_of_projects = number_of_projects

    def display_info(self):
        return (f"Freelancer: {self.name} | email: {self.get_email()} | "
                f"salariu: {self.get_salary():.2f} lei | "
                f"ore: {self.get_working_hours():.2f} | "
                f"proiecte: {self.number_of_projects}")
