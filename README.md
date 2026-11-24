# Python & AI Engineering | Learning Portfolio

**Python fundamentals · Data structures · Object-oriented programming · Git & GitHub**

This repository documents my hands-on progression in Python programming, from small command-line assignments to modular applications with multiple classes, business rules, error handling and automated tests.

I bring an **IT Operations & Digital Channels Support** background to these projects, with a particular interest in clean, maintainable code and practical automation.

> **Learning portfolio:** All applications are educational exercises, not production systems. The descriptions below reflect the source code currently included in this repository.

## Portfolio at a glance

| Learning track | Coursework | Final project |
| --- | --- | --- |
| [Introduction to Python Programming](Introduction_to_Python_Programming/Teme/) | **4 documented assignments** | [Customer & Purchase Analytics](Introduction_to_Python_Programming/Teme/Tema%20finala.py) |
| [Object-Oriented Python and Core Data Structures](Oriented_Python_and_Core_data_structure/Teme/) | **4 documented assignments** | [Advanced Online Sales System](Oriented_Python_and_Core_data_structure/Teme/temafinala/) |
| [Git & GitHub](Into_GitHUB/Lotto/) | Incremental Git exercises | [Lotto 6/49](Into_GitHUB/Lotto/01.exercitiuLotto.py) |

## Featured final projects

### 1. Customer & Purchase Analytics — Introduction to Python

**Course:** Introduction to Python Programming  
**Code:** [View `Tema finala.py`](Introduction_to_Python_Programming/Teme/Tema%20finala.py)

**Problem:** A small online-sales team needs a repeatable way to review a customer's purchase activity, classify the customer and calculate a discount on their next purchase.

**Implemented features**

- Asks for a full name, validates that it contains at least two words, and separates the name into components.
- Collects the number of purchases made in the previous year and validates purchase values entered at the keyboard.
- Calculates annual spending and counts purchases individually exceeding **10,000 RON**.
- Assigns a customer tier using a dedicated `determina_statut()` function.
- Calculates both the discount amount and discounted price for a new item.
- Displays a readable breakdown for the customer.

| Tier | Business rule | Next-purchase discount |
| --- | --- | --- |
| **VIP** | Spending **> 100,000 RON** **and** more than **10 purchases** | **10%** |
| **STANDARD** | Any other case | **5%** |

**Skills demonstrated:** Python functions, input validation, string processing, `while`/`for`, arithmetic, conditional logic, comparisons, logical operators and formatted console output.

```bash
python3 "Introduction_to_Python_Programming/Teme/Tema finala.py"
```

**Why it matters:** This is an end-to-end exercise in translating business requirements into calculations, validation rules and a usable command-line workflow.

### 2. Advanced Online Sales System — OOP Final Project

**Course:** Object-Oriented Python and Core Data Structures  
**Code:** [View full project](Oriented_Python_and_Core_data_structure/Teme/temafinala/)  
**Detailed project guide:** [README](Oriented_Python_and_Core_data_structure/Teme/temafinala/README.md)  
**Tests:** [test_project.py](Oriented_Python_and_Core_data_structure/Teme/temafinala/test_project.py)

**Problem:** Build a modular simulation of an online-sales business that can manage customers, products and employees, combining OOP concepts with practical operations.

**Implemented features**

- **Accounts:** Register users with simple email checks, reject duplicate email addresses and demonstrate authentication and logout behavior.
- **Sales:** Record purchases, check inventory, reduce available stock, maintain purchase histories and track actual purchase values.
- **Discounts:** Give `StandardUser` a **5%** calculation at or below **10,000 RON** of recorded spending, or **10%** above that threshold.
- **Product management:** Add new items and reject invalid or duplicate products, prices and stock quantities with exception handling.
- **Employees:** Model contracted staff and freelancers, record check-in/check-out times, track hours and award a separate **50% bonus** to the employee with the most hours.
- **Automated checks:** Include Python `unittest` cases for class behavior, authentication, purchasing, discounts, inventory and error scenarios.

**Class structure**

| Class | Responsibility |
| --- | --- |
| `Person` | Abstract base class defining shared person details and demo login behavior |
| `Employee` | Salary, attendance, hours and bonus operations |
| `ContractEmployee` | Contract end date |
| `Freelancer` | Assigned project count |
| `User` | Customer profile and purchase history |
| `StandardUser` | Spending-based discount calculations |
| `Product` | Product details, pricing and stock |

**Skills demonstrated:** abstract classes (`ABC`), inheritance, polymorphism, encapsulation, getters/setters, dictionaries, sets, lists, `lambda`, modules, exceptions and automated unit testing.

```bash
cd Oriented_Python_and_Core_data_structure/Teme/temafinala
python3 main.py
python3 main.py --interactive   # Optional keyboard-input demo
python3 -m unittest -v         # Automated tests
```

**Why it matters:** The project combines multiple modules and responsibilities, making it the most substantial demonstration of Python application structure in this portfolio.

> **Security note:** Authentication uses demonstration credentials for OOP practice. It is not a production-ready authentication system.

---

## Introduction to Python Programming — All four homework assignments

**Course folder:** [Browse exercises and homework](Introduction_to_Python_Programming/)  
**Homework folder:** [View all four assignments and the final project](Introduction_to_Python_Programming/Teme/)

### Homework 1 — Weekly Customer Traffic Analysis

**Code:** [01.tema1.py](Introduction_to_Python_Programming/Teme/01.tema1.py)

**Goal:** Compare customer visits across a seven-day week and determine whether the week met specific business conditions.

**What it does:** Reads customer counts for Monday through Sunday, calculates weekly totals and weekday/weekend totals, checks whether Sunday outperformed Saturday and evaluates whether the week met a defined success rule.

**Skills practiced:** variables, `input()`, integer conversion, arithmetic operators, Boolean expressions, comparisons and f-string output.

### Homework 2 — Advanced Weekly Customer Analysis

**Code:** [01.tema2.py](Introduction_to_Python_Programming/Teme/01.tema2.py)

**Goal:** Extend the weekly traffic analysis with more informative decision-making messages.

**What it does:** Calculates customer totals, compares weekend days and weekdays against weekends, and checks whether both, one or neither weekend day exceeded **100 customers**.

**Skills practiced:** `if`/`elif`/`else`, combined Boolean conditions, the conditional expression, user input and formatted reporting.

### Homework 3 — Order & Payment Validation

**Code:** [01.tema3.py](Introduction_to_Python_Programming/Teme/01.tema3.py)

**Goal:** Accept an order only if its basic details meet the exercise rules.

**What it does:** Asks for a product count (**1–50**), a positive order amount and a payment state (`platit`, `neplatit` or `in asteptare`). It continues asking until a valid paid order is supplied, showing distinct messages for unpaid, pending or unknown payment states.

**Skills practiced:** `while`, `continue`, `break`, numerical and string input, validation and conditional branching.

### Homework 4 — Customer Name / Vowel Counter

**Code:** [01.tema4.py](Introduction_to_Python_Programming/Teme/01.tema4.py)

**Goal:** Practice writing reusable functions and processing strings character by character.

**What it does:** Defines `numar_vocale()` to count vowels in a name, including uppercase and lowercase Latin vowels, repeatedly asks for a customer name and ends the loop when a name contains no such vowels.

**Skills practiced:** function definitions, parameters and return values, lists, `for`, membership tests, counters and loop control.

**Final milestone:** [Customer & Purchase Analytics](Introduction_to_Python_Programming/Teme/Tema%20finala.py) brings these fundamentals together in one customer-loyalty application, described in detail above.

---

## Object-Oriented Python and Core Data Structures — All four homework assignments

**Course folder:** [Browse coursework](Oriented_Python_and_Core_data_structure/)  
**Homework folder:** [View all four assignments and the final project](Oriented_Python_and_Core_data_structure/Teme/)

### Homework 1 — Product Inventory & Sales Analysis

**Code:** [01.tema1.py](Oriented_Python_and_Core_data_structure/Teme/tema1/01.tema1.py)

**Goal:** Analyze product sales recorded in a Python dictionary.

**What it does:** Calculates total units sold; identifies highest- and lowest-selling products; flags products with fewer than **50** sales; rejects negative sales quantities; adds a missing webcam item and updates monitor sales before recalculating the analysis.

**Skills practiced:** dictionaries, `.items()`, loops, functions, `sum()`, `min()`, `max()`, `lambda`-style key selection and validation.

### Homework 2 — Modular Sales Analysis & Refactoring

**Code:** [main.py](Oriented_Python_and_Core_data_structure/Teme/tema2/main.py) · [sales_operations.py](Oriented_Python_and_Core_data_structure/Teme/tema2/sales_operations.py)

**Goal:** Refactor the inventory analysis into a reusable module instead of keeping every operation in one script.

**What it does:** Separates the application entry point from functions for input validation, sales totals, highest/lowest sellers, safe product lookup, adding missing items, updating quantities and identifying products with low sales.

**Skills practiced:** modules and imports, functional decomposition, dictionaries, `try`/`except`, `KeyError`, `filter()` and `lambda`.

### Homework 3 — Product, Employee & User Classes

**Code:** [View `tema3/`](Oriented_Python_and_Core_data_structure/Teme/tema3/) · [main.py](Oriented_Python_and_Core_data_structure/Teme/tema3/main.py)

**Goal:** Model an online store using separate Python classes for important business entities.

**What it does:** Creates `Product`, `Employee` and `User` classes; instantiates products, employees and customers; demonstrates stock checks, basic email verification, salary increases, adding purchased products and spending summaries.

**Skills practiced:** class definitions, constructors (`__init__`), instance attributes, object methods, imports and lists of objects.

### Homework 4 — Abstraction, Inheritance & Encapsulation

**Code:** [View `tema4/`](Oriented_Python_and_Core_data_structure/Teme/tema4/) · [main.py](Oriented_Python_and_Core_data_structure/Teme/tema4/main.py)

**Goal:** Extend the earlier store model with shared behavior and controlled access to object properties.

**What it does:** Introduces an abstract `Person` class; demonstrates inheritance in `Employee` and `User`; uses getters and setters for several properties; handles an intentionally invalid product price; and compares `display_info()` behavior across object types.

**Skills practiced:** abstract base classes, inheritance, encapsulation, method overriding, polymorphism and exception handling.

**Final milestone:** [Advanced Online Sales System](Oriented_Python_and_Core_data_structure/Teme/temafinala/) expands the model with additional employee and user types, real purchase quantities, time tracking, discounts and automated tests, described in detail above.

---

## Git & GitHub Practice — Lotto 6/49

**Code:** [01.exercitiuLotto.py](Into_GitHUB/Lotto/01.exercitiuLotto.py)

A console lottery exercise developed in stages to learn Git version control. The Python application generates **six different numbers** from 1 to 49, lets the user enter a valid six-number ticket, counts matches and prints a result for prize categories **1–4** (six, five, four or three correct guesses).

**Skills practiced:** classes, `random.sample()`, sets of unique choices through validation, `try`/`except`, loops, `git status`, `git add`, `git diff`, `git commit`, `git log` and `git push`.

```bash
python3 Into_GitHUB/Lotto/01.exercitiuLotto.py
```

---

## Running projects locally

**Requirements:** Python 3; Git if cloning the repository. The exercises use the Python standard library and work in the terminal on macOS or other systems with Python installed.

```bash
git clone https://github.com/raduiamandache/cursAI-proiecte.git
cd cursAI-proiecte

# Example: Intro Python final project
python3 "Introduction_to_Python_Programming/Teme/Tema finala.py"

# Example: OOP Homework 2
python3 Oriented_Python_and_Core_data_structure/Teme/tema2/main.py
```

Some exercises prompt for keyboard input. For the OOP final project, enter its own folder before running `main.py` and its tests.

## Development environment and topics

**Tools:** Python 3, VS Code, Git, GitHub, macOS Terminal  
**Topics:** data types, conditions, loops, string processing, functions, dictionaries, sets, modules, classes, inheritance, abstraction, encapsulation, polymorphism, exceptions and `unittest`.

## Learning timeline

- **Python basics:** four incremental homework assignments, followed by customer purchase analysis.
- **OOP and data structures:** four assignments developing sales analytics and class design, followed by the multi-module online-sales final project.
- **24 November 2026:** Git/GitHub practical exercises with Lotto 6/49.

I update this portfolio as I complete additional courses, exercises and projects.

## Author

**Radu-Gabriel Iamandache**  
IT Operations & Digital Channels Support | Python & AI Engineering Learner  
[GitHub profile](https://github.com/raduiamandache)
