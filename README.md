# Python & AI Engineering | Learning Portfolio

**Python fundamentals · Data structures · Object-oriented programming · Git & GitHub · REST APIs · Data management**

This repository documents my hands-on progression in Python programming, from command-line assignments to modular applications with business rules, error handling, automated tests and external API integrations.

I bring an **IT Operations & Digital Channels Support** background to these projects, with a particular interest in clean, maintainable code and practical automation.

> **Learning portfolio:** These applications are educational exercises, not production systems. Course notebooks and practical implementations are documented separately.

## Portfolio at a glance

| Learning track | Coursework | Final project |
| --- | --- | --- |
| [Introduction to Python Programming](Introduction_to_Python_Programming/Teme/) | 4 assignments | [Customer & Purchase Analytics](Introduction_to_Python_Programming/Teme/Tema%20finala.py) |
| [Object-Oriented Python and Core Data Structures](Oriented_Python_and_Core_data_structure/Teme/) | 4 assignments | [Advanced Online Sales System](Oriented_Python_and_Core_data_structure/Teme/temafinala/) |
| [Git & GitHub](Into_GitHUB/Lotto/) | Incremental Git exercises | [Lotto 6/49](Into_GitHUB/Lotto/01.exercitiuLotto.py) |
| [Data Management and Storage with Python](Data_Management_and_Storage_with_Python/) | 8 notebooks and 7 practical exercises | In progress |

## Featured final projects

### 1. Customer & Purchase Analytics — Introduction to Python

**Code:** [View final project](Introduction_to_Python_Programming/Teme/Tema%20finala.py)

**Problem:** A small online-sales team needs a repeatable way to review customer purchase activity, classify customers and calculate discounts on future purchases.

**Implemented features**

- Validates full names and separates name components.
- Collects annual purchase counts and validates purchase values.
- Calculates annual spending and counts purchases individually exceeding 10,000 RON.
- Assigns customer tiers using `determina_statut()`.
- Calculates discount amounts and discounted prices, presenting a readable summary.

| Tier | Business rule | Next-purchase discount |
| --- | --- | --- |
| VIP | Spending > 100,000 RON and more than 10 purchases | 10% |
| STANDARD | Any other case | 5% |

**Skills demonstrated:** functions, input validation, strings, loops, arithmetic, conditional logic, Boolean expressions and formatted output.

```bash
python3 "Introduction_to_Python_Programming/Teme/Tema finala.py"
```

**Why it matters:** An end-to-end exercise in translating business requirements into calculations, validation rules and a usable command-line workflow.

### 2. Advanced Online Sales System — OOP Final Project

**Code:** [View full project](Oriented_Python_and_Core_data_structure/Teme/temafinala/) · [Project documentation](Oriented_Python_and_Core_data_structure/Teme/temafinala/README.md) · [Automated tests](Oriented_Python_and_Core_data_structure/Teme/temafinala/test_project.py)

**Problem:** Build a modular simulation of an online-sales business that manages customers, products and employees through object-oriented design.

**Implemented features**

- **Accounts:** Registration, basic email validation, duplicate-email prevention, demonstration authentication and logout.
- **Sales:** Purchase recording, inventory checks, stock updates, purchase histories and actual purchase values.
- **Discounts:** StandardUser discount calculation of 5% at or below 10,000 RON of spending, or 10% above that threshold.
- **Product management:** Add products and reject invalid or duplicate products, prices and stock quantities through exception handling.
- **Employees:** Contracted staff and freelancers, check-in/check-out, hours tracking and a separate 50% bonus for the employee with the most hours.
- **Automated checks:** Python unittest cases covering authentication, purchases, discounts, inventory, class behavior and errors.

| Class | Responsibility |
| --- | --- |
| `Person` | Abstract base class and shared demonstration login behavior |
| `Employee` | Salary, attendance, hours and bonuses |
| `ContractEmployee` | Contract end date |
| `Freelancer` | Assigned project count |
| `User` | Customer profile and purchase history |
| `StandardUser` | Spending-based discounts |
| `Product` | Product details, pricing and stock |

**Skills demonstrated:** abstract classes, inheritance, polymorphism, encapsulation, getters/setters, dictionaries, sets, lists, lambda expressions, modules, exceptions and unit testing.

```bash
cd Oriented_Python_and_Core_data_structure/Teme/temafinala
python3 main.py
python3 main.py --interactive
python3 -m unittest -v
```

**Why it matters:** This multi-module application demonstrates the separation of responsibilities and practical implementation of business logic.

> Authentication is for educational demonstration only and is not production-ready.

---

## Introduction to Python Programming — Homework assignments

[Course folder](Introduction_to_Python_Programming/) · [All assignments](Introduction_to_Python_Programming/Teme/)

### Homework 1 — Weekly Customer Traffic Analysis

**Code:** [01.tema1.py](Introduction_to_Python_Programming/Teme/01.tema1.py)

Collects daily customer counts, calculates weekly and weekday/weekend totals, compares Sunday with Saturday and evaluates a defined weekly success rule.

**Skills:** variables, input, integer conversion, arithmetic, Boolean expressions and f-strings.

### Homework 2 — Advanced Weekly Customer Analysis

**Code:** [01.tema2.py](Introduction_to_Python_Programming/Teme/01.tema2.py)

Extends the weekly analysis with conditional reporting and checks whether both, one or neither weekend day exceeded 100 customers.

**Skills:** if/elif/else, combined conditions, conditional expressions and formatted reporting.

### Homework 3 — Order & Payment Validation

**Code:** [01.tema3.py](Introduction_to_Python_Programming/Teme/01.tema3.py)

Validates a product count of 1–50, a positive order amount and payment status. Repeats until a valid paid order is supplied, with distinct messages for unpaid, pending and unknown states.

**Skills:** while, continue, break, input validation and branching.

### Homework 4 — Customer Name / Vowel Counter

**Code:** [01.tema4.py](Introduction_to_Python_Programming/Teme/01.tema4.py)

Uses `numar_vocale()` to count uppercase and lowercase Latin vowels in customer names, repeating until a name contains no such vowels.

**Skills:** functions, parameters, return values, lists, membership tests and counters.

**Final milestone:** [Customer & Purchase Analytics](Introduction_to_Python_Programming/Teme/Tema%20finala.py).

---

## Object-Oriented Python and Core Data Structures — Homework assignments

[Course folder](Oriented_Python_and_Core_data_structure/) · [All assignments](Oriented_Python_and_Core_data_structure/Teme/)

### Homework 1 — Product Inventory & Sales Analysis

**Code:** [01.tema1.py](Oriented_Python_and_Core_data_structure/Teme/tema1/01.tema1.py)

Calculates total units sold, identifies best and worst sellers, flags products below 50 sales, rejects negative quantities and updates the inventory before recalculating results.

**Skills:** dictionaries, items, loops, functions, sum, min, max and validation.

### Homework 2 — Modular Sales Analysis & Refactoring

**Code:** [main.py](Oriented_Python_and_Core_data_structure/Teme/tema2/main.py) · [sales_operations.py](Oriented_Python_and_Core_data_structure/Teme/tema2/sales_operations.py)

Separates the application entry point from reusable functions for validation, sales totals, product lookup, inventory updates and low-sales filtering.

**Skills:** modules, imports, functional decomposition, try/except, KeyError, filter and lambda.

### Homework 3 — Product, Employee & User Classes

**Code:** [View assignment](Oriented_Python_and_Core_data_structure/Teme/tema3/) · [main.py](Oriented_Python_and_Core_data_structure/Teme/tema3/main.py)

Models an online store with Product, Employee and User classes, demonstrating stock checks, basic email verification, salary increases, purchased products and spending summaries.

**Skills:** constructors, instance attributes, methods, imports and lists of objects.

### Homework 4 — Abstraction, Inheritance & Encapsulation

**Code:** [View assignment](Oriented_Python_and_Core_data_structure/Teme/tema4/) · [main.py](Oriented_Python_and_Core_data_structure/Teme/tema4/main.py)

Introduces an abstract Person class, Employee and User inheritance, controlled property access, invalid price handling and polymorphic display behavior.

**Skills:** abstract base classes, inheritance, encapsulation, overriding, polymorphism and exceptions.

**Final milestone:** [Advanced Online Sales System](Oriented_Python_and_Core_data_structure/Teme/temafinala/).

---

## Git & GitHub Practice — Lotto 6/49

**Code:** [01.exercitiuLotto.py](Into_GitHUB/Lotto/01.exercitiuLotto.py)

A console lottery exercise developed incrementally to practice version control. Generates six unique numbers from 1 to 49, validates a user ticket, counts matches and reports prize categories 1–4 (six, five, four or three matches).

**Skills:** classes, random.sample, unique-number validation, exceptions, loops, git status, add, diff, commit, log and push.

```bash
python3 Into_GitHUB/Lotto/01.exercitiuLotto.py
```

---

## Data Management and Storage with Python

**Course folder:** [Browse coursework](Data_Management_and_Storage_with_Python/)

**Status:** In progress — Live Sessions 1 and 2 covered.

This module extends Python fundamentals into structured data processing, file management, REST API integration and practical automation.

### Live Session 1 — File Handling and API Fundamentals

**Course materials:** [Curs1](Data_Management_and_Storage_with_Python/Curs1/)

| No. | Notebook | Practical focus |
| --- | --- | --- |
| 01 | [Text files](Data_Management_and_Storage_with_Python/Curs1/01.lucru_cu_fisiere_text.ipynb) | Read, write and append; context managers and file modes |
| 02 | [CSV files](Data_Management_and_Storage_with_Python/Curs1/02.lucru_cu_fisiere_csv.ipynb) | Manual parsing, string manipulation and DictReader |
| 03 | [JSON files](Data_Management_and_Storage_with_Python/Curs1/03.lucru_cu_fisier_json.ipynb) | Serialization, deserialization and local persistence |
| 04 | [HTTP requests](Data_Management_and_Storage_with_Python/Curs1/04.requests.ipynb) | HTTP GET, status codes and saving HTML |
| 05 | [Library installation](Data_Management_and_Storage_with_Python/Curs1/05.instalarea_unei_librarii.ipynb) | PyPI and pip package management |
| 06 | [JSON with Requests](Data_Management_and_Storage_with_Python/Curs1/06.citirea_unui_json_cu_requests.ipynb) | Retrieve and save JSON and HTML responses from HTTPBin |
| 07 | [Country code lookup](Data_Management_and_Storage_with_Python/Curs1/07.exercitiu_tari.ipynb) | API integration and dictionary reversal for name-based lookups |
| 08 | [Europe and South America](Data_Management_and_Storage_with_Python/Curs1/08.exercitiu_europa_america_de_sud.ipynb) | Combine country and continent datasets, filter and sort countries |

Original course notebooks are retained alongside their companion text, CSV, JSON and HTML files.

### Live Session 2 — REST APIs, Data Formats and Binary Files

**Code:** [Curs2](Data_Management_and_Storage_with_Python/Curs2/)

| No. | Exercise | Practical focus |
| --- | --- | --- |
| 01 | [Random User — JSON](Data_Management_and_Storage_with_Python/Curs2/01_random_user.py) | Deserialize JSON, navigate nested dictionaries and lists, format names according to gender |
| 02 | [Random User — CSV](Data_Management_and_Storage_with_Python/Curs2/02_random_user_csv.py) | Parse CSV responses with csv.DictReader |
| 03 | [Random User — XML](Data_Management_and_Storage_with_Python/Curs2/03_random_user_XML.py) | Parse XML and extract nested elements with ElementTree |
| 04 | [Image download](Data_Management_and_Storage_with_Python/Curs2/04_download_image.py) | Retrieve binary content and save JPEG files |
| 05 | [Random User — YAML](Data_Management_and_Storage_with_Python/Curs2/05_random_user_yaml.py) | Deserialize YAML with PyYAML |
| 06 | [Dad Joke — JSON](Data_Management_and_Storage_with_Python/Curs2/06_dad_joke_json.py) | HTTP Accept headers and JSON content negotiation |
| 07 | [Dad Joke — Search and image download](Data_Management_and_Storage_with_Python/Curs2/07_dad_joke_search.py) | Keyword searches, query parameters, joke ID extraction and PNG downloads |

### Practical API Integration

The Random User exercises demonstrate how equivalent user information can be processed using JSON, CSV, XML and YAML. The Dad Joke exercises introduce content negotiation, keyword-based searches and downloading images associated with API results.

**Example output files:** [user.jpg](Data_Management_and_Storage_with_Python/Curs2/user.jpg) and [joke.png](Data_Management_and_Storage_with_Python/Curs2/joke.png).

| Technology | Purpose |
| --- | --- |
| `requests` | HTTP communication and REST API integration |
| `json` | Structured data serialization and deserialization |
| `csv` | Tabular data processing |
| `xml.etree.ElementTree` | XML parsing |
| `PyYAML` | YAML data processing |
| Jupyter Notebook | Interactive learning and experimentation |
| Binary file I/O | Download and persistence of image files |

**External services:** [Random User API](https://randomuser.me/), [Dad Joke API](https://icanhazdadjoke.com/api), [HTTPBin](https://httpbin.org/) and Country.io.

```bash
python3 -m pip install requests pyyaml
cd Data_Management_and_Storage_with_Python/Curs2
python3 01_random_user.py
python3 07_dad_joke_search.py
```

API exercises require an internet connection and working external endpoints. Run the first-session notebooks in a Jupyter-compatible environment with their companion files in the same directory. API response formats may change over time.

**Skills practiced:** HTTP GET, status codes, headers, query parameters, serialization, deserialization, structured data extraction, dictionary transformations, multi-source data integration and text/binary file handling.

**Why it matters:** These exercises establish a practical foundation for data ingestion, system integrations, IT Operations automation, DevOps workflows and future AI data-processing applications.

---

## Running projects locally

**Requirements:** Python 3 and Git. Earlier exercises primarily use the standard library. The data management module additionally requires Requests and PyYAML; notebooks require a Jupyter-compatible environment.

```bash
git clone https://github.com/raduiamandache/cursAI-proiecte.git
cd cursAI-proiecte

python3 -m pip install requests pyyaml

# Intro Python final project
python3 "Introduction_to_Python_Programming/Teme/Tema finala.py"

# OOP Homework 2
python3 Oriented_Python_and_Core_data_structure/Teme/tema2/main.py
```

Some exercises prompt for keyboard input. For the OOP final project, enter its own folder before running main.py and its tests.

## Development environment and topics

**Tools:** Python 3, VS Code, Jupyter Notebook, Git, GitHub, macOS Terminal.

**Topics:** data types, conditions, loops, string processing, functions, dictionaries, sets, modules, classes, inheritance, abstraction, encapsulation, polymorphism, exceptions, unittest, HTTP APIs, JSON, CSV, XML, YAML and file persistence.

## Learning timeline

- **Python fundamentals:** Four incremental homework assignments and Customer & Purchase Analytics.
- **OOP and data structures:** Four assignments and the multi-module Advanced Online Sales System.
- **November 2026:** Git/GitHub practical exercises with Lotto 6/49.
- **26 November 2026:** Data Management and Storage with Python — Live Session 1, file handling and API fundamentals (course materials recovered).
- **3 December 2026:** Data Management and Storage with Python — Live Session 2, REST API integration and structured data formats.

This portfolio is updated as additional courses, exercises and projects are completed.

## Author

**Radu-Gabriel Iamandache**  
IT Operations & Digital Channels Support | Python & AI Engineering Learner  
[GitHub profile](https://github.com/raduiamandache)
