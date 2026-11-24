# Python & AI Engineering | Learning Portfolio

A collection of hands-on Python projects, coursework assignments, and practical Git exercises documenting my progression from **Python fundamentals** to **object-oriented programming (OOP)** and structured application development.

I'm building this portfolio alongside my experience in **IT Operations and Digital Channels Support**, with a focus on writing maintainable code, handling real-world data, and developing automation skills.

> **Portfolio focus:** The final projects are highlighted below because they combine several concepts into larger, end-to-end solutions. All projects are educational, command-line Python applications.

## Featured projects

### 1. Customer & Purchase Analytics — Introduction to Python Final Project

**Course:** Introduction to Python Programming  
**Source code:** [View final project](Introduction_to_Python_Programming/Teme/Tema%20finala.py)

**Project overview**

A command-line application that analyzes a customer's purchases over the previous year and determines their eligibility for a discount on a future order. The project models a simple customer-loyalty workflow for an online sales business.

**What the program does**

- Requests a full name and keeps asking until at least two words are provided.
- Separates the customer's first and last name for further processing.
- Reads the number of purchases and validates the entered amounts.
- Calculates **total annual spending** and counts individual purchases exceeding **10,000 RON**.
- Assigns a customer status using the business rules below.
- Calculates the discount value and the final price of the customer's next item.
- Displays a readable customer summary and the purchase calculation.

| Customer status | Rule | Discount on next purchase |
| --- | --- | --- |
| **VIP** | Total spending **> 100,000 RON** **and** more than **10 purchases** | **10%** |
| **STANDARD** | All other cases | **5%** |

**Python concepts:** functions, `while` and `for` loops, input validation, strings and `split()`, numerical conversion, logical conditions, arithmetic, and formatted output.

**Run from the repository root:**

```bash
python3 "Introduction_to_Python_Programming/Teme/Tema finala.py"
```

**What this project demonstrates:** implementing business rules from requirements, validating interactive inputs, aggregating transactional data, and translating results into user-friendly output.

---

### 2. Advanced Online Sales System — OOP Final Project

**Course:** Object-Oriented Python and Core Data Structures  
**Project folder:** [View source files](Oriented_Python_and_Core_data_structure/Teme/temafinala/)  
**Detailed documentation:** [Project README](Oriented_Python_and_Core_data_structure/Teme/temafinala/README.md)  
**Automated tests:** [test_project.py](Oriented_Python_and_Core_data_structure/Teme/temafinala/test_project.py)

**Project overview**

A modular, command-line simulation of an online sales company. It brings together customer accounts, product inventory, purchasing, employee information, work-hour tracking, and discount policies in a multi-file OOP application.

**Main capabilities**

- **Customer accounts:** register users, check email validity, prevent duplicate email registrations, and demonstrate login/logout behavior.
- **Products & inventory:** add products, reject invalid prices or stock values, check inventory levels, and update stock after purchases.
- **Purchase history:** store purchased product quantities and track spending using the transaction price at the time of purchase.
- **Customer discounts:** calculate **5%** for `StandardUser` customers with spending at or below **10,000 RON**, and **10%** above that threshold. The demo displays a theoretical discount against recorded spending.
- **Employees:** represent contracted employees and freelancers, log check-in/check-out times, and calculate working hours.
- **Bonus calculation:** identify the employee with the most recorded hours and calculate a **50% bonus**, separately from base salary.
- **Robustness:** handle invalid product data, insufficient stock, invalid purchase quantities, and failed authentication attempts.
- **Testing:** include a `unittest` suite for account behavior, inventory, purchasing, discount boundaries, timesheets, and error handling.

**OOP architecture**

| Class | Responsibility |
| --- | --- |
| `Person` | Abstract base class for shared profile details and demo authentication |
| `Employee` | Salary management, check-in/check-out, worked hours, and bonuses |
| `ContractEmployee` | Employee with a contract expiration date |
| `Freelancer` | Employee with an associated project count |
| `User` | Customer details and purchase history |
| `StandardUser` | Spending-based discount rules |
| `Product` | Product details, private pricing, and stock management |

**Python concepts:** abstract classes (`ABC`), inheritance, encapsulation, polymorphism, getters/setters, dictionaries, sets, lists, `lambda`, exceptions, modules, and unit testing.

**Run from the repository root:**

```bash
cd Oriented_Python_and_Core_data_structure/Teme/temafinala
python3 main.py
```

To try the optional interactive data-entry flow:

```bash
python3 main.py --interactive
```

To run the included automated tests:

```bash
python3 -m unittest -v
```

**Example scenario in the project:** a customer purchases three laptops and two mice for a recorded total of **10,650 RON**, qualifying for the **10%** discount tier. Employee attendance data is also used to determine who receives the work-hours bonus.

**What this project demonstrates:** organizing a larger Python application into reusable classes and modules; separating responsibilities; expressing business rules; validating operations; and covering edge cases with tests.

> **Scope note:** Authentication in this project is for learning OOP concepts. It uses demonstration credentials and is **not** a production security implementation.

---

## Object-Oriented Python — Homework projects

These assignments build progressively toward the final online sales system.

### Homework 1 — Product Inventory & Sales Analysis

**Code:** [01.tema1.py](Oriented_Python_and_Core_data_structure/Teme/tema1/01.tema1.py)

Analyzes a dictionary of product sales, calculates total units sold, identifies best- and worst-selling products, flags products with fewer than 50 sales, checks for negative quantities, and recalculates results after inventory data changes.

**Key concepts:** dictionaries, iteration, functions, `sum()`, `min()`, `max()`, and data validation.

### Homework 2 — Modular Sales Analysis & Refactoring

**Code:** [main.py](Oriented_Python_and_Core_data_structure/Teme/tema2/main.py) · [sales_operations.py](Oriented_Python_and_Core_data_structure/Teme/tema2/sales_operations.py)

Refactors the inventory analysis into a separate module of reusable functions. Adds stricter validation, safe product lookups and updates, handling of missing items, and filtering of low-selling products.

**Key concepts:** modular programming, reusable functions, exception handling, dictionaries, `filter()`, and `lambda`.

### Homework 3 — Online Store Domain Classes

**Code:** [View project files](Oriented_Python_and_Core_data_structure/Teme/tema3/)

Introduces `Product`, `Employee`, and `User` classes in separate modules. Demonstrates product inventory checks, basic employee email verification and salary increases, customer purchase history, and spending calculations through a main application script.

**Key concepts:** class design, constructors, instance attributes, methods, object composition, and imports.

### Homework 4 — Inheritance, Encapsulation & Polymorphism

**Code:** [View project files](Oriented_Python_and_Core_data_structure/Teme/tema4/)

Extends the store model with a shared `Person` abstraction, inherited employee/customer behavior, controlled access to attributes, and different `display_info()` implementations. Includes invalid-input handling and demonstrations of getters/setters.

**Key concepts:** abstraction, inheritance, encapsulation, polymorphism, method overriding, and defensive programming.

---

## Introduction to Python — Homework projects

| Assignment | Project focus | Source |
| --- | --- | --- |
| **Homework 1** | Weekly customer traffic: totals, weekday vs. weekend comparisons, and success conditions | [View code](Introduction_to_Python_Programming/Teme/01.tema1.py) |
| **Homework 2** | Expanded weekly customer analysis with conditional business messages and weekend thresholds | [View code](Introduction_to_Python_Programming/Teme/01.tema2.py) |
| **Homework 3** | Order validation using product count, order amount, and payment status | [View code](Introduction_to_Python_Programming/Teme/01.tema3.py) |
| **Homework 4** | Reusable vowel-counting function with repeated user input and a stopping condition | [View code](Introduction_to_Python_Programming/Teme/01.tema4.py) |

Together, these assignments cover data types, operators, conditions, loops, functions, string handling, and interactive programs.

---

## Git Practice Project — Lotto 6/49

**Course:** Introduction to Git & GitHub  
**Source code:** [01.exercitiuLotto.py](Into_GitHUB/Lotto/01.exercitiuLotto.py)

A command-line lottery game created through incremental Git exercises:

1. Generate random numbers from **1 to 49** using a `Lotto` class.
2. Draw **six unique numbers** with `random.sample()`.
3. Introduce a `Ticket` class to collect and validate six different player-selected numbers.
4. Compare the ticket to the draw and count matching numbers.
5. Report the prize category: **6 matches = Category 1; 5 = Category 2; 4 = Category 3; 3 = Category 4**.

**Git concepts practiced:** `git status`, `git add`, staging, `git diff`, `git diff --cached`, `git commit`, and `git log --oneline`.

```bash
python3 Into_GitHUB/Lotto/01.exercitiuLotto.py
```

---

## Repository structure

```text
cursAI-proiecte/
├── Introduction_to_Python_Programming/
│   ├── Curs 1/ ... Curs 7/
│   └── Teme/
│       ├── 01.tema1.py ... 01.tema4.py
│       └── Tema finala.py
├── Oriented_Python_and_Core_data_structure/
│   ├── Curs1/ ... Curs4/
│   └── Teme/
│       ├── tema1/
│       ├── tema2/
│       ├── tema3/
│       ├── tema4/
│       └── temafinala/
├── IntoToGitHub/           # Earlier Git learning materials
├── Into_GitHUB/Lotto/      # Lotto practice project
└── README.md
```

The coursework folders also contain additional exercises and learning materials. The tree above is an overview rather than a complete file listing.

## Tools & technologies

**Language:** Python 3  
**Development:** Visual Studio Code, macOS, Terminal  
**Version control:** Git, GitHub  
**Core skills:** procedural programming, collections, data validation, modular design, OOP, exception handling, and `unittest`

## How to explore the portfolio

```bash
git clone https://github.com/raduiamandache/cursAI-proiecte.git
cd cursAI-proiecte
```

Open a project from the links above and follow its run instructions. Most projects use Python's standard library and are designed to run locally from the command line. Some require interactive input.

## Learning progress

- **Python foundations:** expressions, branching, loops, functions, strings, and practical input validation.
- **Python final project:** customer purchase analysis, VIP/STANDARD classification, and discount calculation.
- **OOP & core data structures:** collections, modularity, classes, inheritance, encapsulation, abstraction, and testing.
- **OOP final project:** multi-module online sales system with customers, inventory, employees, and automated test coverage.
- **2026-11-24 — Git & GitHub:** incremental Lotto 6/49 development and version-control workflow.

This is a continuously evolving learning portfolio. New coursework and project documentation will be added as modules are completed.

## Author

**Radu-Gabriel Iamandache**  
IT Operations & Digital Channels Support | Python & AI Engineering Learner  
[GitHub profile](https://github.com/raduiamandache)
