# Python & AI Engineering | Learning Portfolio

**Python fundamentals · Data structures · Object-oriented programming · Git & GitHub · REST APIs · Data management · HTML**

This repository documents my hands-on progression in Python programming, from command-line assignments to modular applications with business rules, error handling, automated tests and external API integrations.

I bring an **IT Operations & Digital Channels Support** background to these projects, with a particular interest in clean, maintainable code and practical automation.

> **Learning portfolio:** These applications are educational exercises, not production systems. Course notebooks and practical implementations are documented separately.

## Portfolio at a glance

| Learning track | Coursework | Final project |
| --- | --- | --- |
| [Introduction to Python Programming](Introduction_to_Python_Programming/) | 7 live sessions · 4 assignments | [Customer & Purchase Analytics](Introduction_to_Python_Programming/Teme/Tema%20finala.py) |
| [Object-Oriented Python and Core Data Structures](Oriented_Python_and_Core_data_structure/) | 4 live sessions · 4 assignments | [Advanced Online Sales System](Oriented_Python_and_Core_data_structure/Teme/temafinala/) |
| [Git & GitHub](Into_GitHUB/Lotto/) | 1 course · practical exercise | [Lotto 6/49](Into_GitHUB/Lotto/01.exercitiuLotto.py) |
| [Data Management and Storage with Python](Data_Management_and_Storage_with_Python/) | 4 live sessions · 24 learning items | In progress |

## Contents

1. [Introduction to Python Programming](#1-introduction-to-python-programming)
2. [Object-Oriented Python and Core Data Structures](#2-object-oriented-python-and-core-data-structures)
3. [Git & GitHub](#3-git--github)
4. [Data Management and Storage with Python](#4-data-management-and-storage-with-python)
5. [Running projects locally](#running-projects-locally)

---

## 1. Introduction to Python Programming

**Course folder:** [Browse all materials](Introduction_to_Python_Programming/)

**Status:** Completed coursework and final project.

### Course 1 — Python Essentials

**Code:** [Course 1](Introduction_to_Python_Programming/Curs%201/)

Hello World, arithmetic operations, basic data types, strings and an introductory practice task.

### Course 2 — Variables, Types and User Input

**Code:** [Course 2](Introduction_to_Python_Programming/Curs%202/)

Syntax and logic errors, variables and constants, mathematical operations, type conversion, keyboard input, rounding, accounting approximation and currency conversion.

### Course 3 — Conditional Logic and Practical Calculations

**Code:** [Course 3](Introduction_to_Python_Programming/Curs%203/)

Circle radius calculations with and without the math module, freelancer calculations, conditions, VAT calculations with DRY refactoring and age-based branching.

### Course 4 — Recap and While Loops

**Code:** [Course 4](Introduction_to_Python_Programming/Curs%204/)

Recap notebook, even/odd number checks and while-loop practice.

### Course 5 — Loops and Number Games

**Code:** [Course 5](Introduction_to_Python_Programming/Curs%205/)

Random number guessing, repeated attempts, a three-attempt limit and the BOLTZ number exercise using while and for loops.

### Course 6 — Functions, Lists and Iteration

**Code:** [Course 6](Introduction_to_Python_Programming/Curs%206/)

Year ranges, rectangle rendering, separating odd and even numbers and pairwise addition of lists of equal or unequal lengths.

### Course 7 — Functions and Calendar Logic

**Code:** [Course 7](Introduction_to_Python_Programming/Curs%207/)

Access-validation functions, alternative condition structures, month lookup and leap-year calculations.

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

### Final Project — Customer & Purchase Analytics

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

---

## 2. Object-Oriented Python and Core Data Structures

**Course folder:** [Browse all materials](Oriented_Python_and_Core_data_structure/) · [PDF course materials](Oriented_Python_and_Core_data_structure/cursuri/)

**Status:** Completed coursework and final project. Live sessions and PDF materials are kept separate.

### Course 1 — Dictionaries and String Processing

**Code:** [Course 1](Oriented_Python_and_Core_data_structure/Curs1/)

Grade lookup, multilingual greetings, reusable greeting functions and palindrome checking.

### Course 2 — Collections and Introduction to Classes

**Code:** [Course 2](Oriented_Python_and_Core_data_structure/Curs2/)

Word filtering, second-smallest distinct value using sorted sets, and an Account class with deposits, withdrawals and balance validation.

### Course 3 — Text Processing and Object-Oriented Calculations

**Code:** [Course 3](Oriented_Python_and_Core_data_structure/Curs3/)

Vowel/consonant counting, a text-processing class, string reversal and a multi-currency banknote calculation class.

### Course 4 — Practical Class Design

**Code:** [Course 4](Oriented_Python_and_Core_data_structure/Curs4/)

Employee salary operations, Point geometry and distance calculations, and an STBCard simulation with credit, journey validation and recharging.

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

### Final Project — Advanced Online Sales System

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

## 3. Git & GitHub

**Course folder:** [Browse Git coursework](Into_GitHUB/)

### Course 1 — Version Control Fundamentals

**Course material:** [01.curs1.txt](Into_GitHUB/01.curs1.txt)

Git practice and repository workflow, including staging, commits and pushing changes as demonstrated in the practical exercise below.

### Practical Project — Lotto 6/49

**Code:** [01.exercitiuLotto.py](Into_GitHUB/Lotto/01.exercitiuLotto.py)

A console lottery exercise developed incrementally to practice version control. Generates six unique numbers from 1 to 49, validates a user ticket, counts matches and reports prize categories 1–4 (six, five, four or three matches).

**Skills:** classes, random.sample, unique-number validation, exceptions, loops, git status, add, diff, commit, log and push.

```bash
python3 Into_GitHUB/Lotto/01.exercitiuLotto.py
```

---

## 4. Data Management and Storage with Python

**Course folder:** [Browse coursework](Data_Management_and_Storage_with_Python/)

**Status:** In progress — Live Sessions 1, 2, 3 and 4 covered.

This module extends Python fundamentals into structured data processing, file management, REST API integration and practical automation.

### Course 1 (Live) — File Handling and API Fundamentals

**Course materials:** [Curs1](Data_Management_and_Storage_with_Python/Curs1/)

#### Exercise 01 — Text files

**Code:** [Text files](Data_Management_and_Storage_with_Python/Curs1/01.lucru_cu_fisiere_text.ipynb)

Read, write and append; context managers and file modes.

#### Exercise 02 — CSV files

**Code:** [CSV files](Data_Management_and_Storage_with_Python/Curs1/02.lucru_cu_fisiere_csv.ipynb)

Manual parsing, string manipulation and DictReader.

#### Exercise 03 — JSON files

**Code:** [JSON files](Data_Management_and_Storage_with_Python/Curs1/03.lucru_cu_fisier_json.ipynb)

Serialization, deserialization and local persistence.

#### Exercise 04 — HTTP requests

**Code:** [HTTP requests](Data_Management_and_Storage_with_Python/Curs1/04.requests.ipynb)

HTTP GET, status codes and saving HTML.

#### Exercise 05 — Library installation

**Code:** [Library installation](Data_Management_and_Storage_with_Python/Curs1/05.instalarea_unei_librarii.ipynb)

PyPI and pip package management.

#### Exercise 06 — JSON with Requests

**Code:** [JSON with Requests](Data_Management_and_Storage_with_Python/Curs1/06.citirea_unui_json_cu_requests.ipynb)

Retrieve and save JSON and HTML responses from HTTPBin.

#### Exercise 07 — Country code lookup

**Code:** [Country code lookup](Data_Management_and_Storage_with_Python/Curs1/07.exercitiu_tari.ipynb)

API integration and dictionary reversal for name-based lookups.

#### Exercise 08 — Europe and South America

**Code:** [Europe and South America](Data_Management_and_Storage_with_Python/Curs1/08.exercitiu_europa_america_de_sud.ipynb)

Combine country and continent datasets, filter and sort countries.

Original course notebooks are retained alongside their companion text, CSV, JSON and HTML files.

### Course 2 (Live) — REST APIs, Data Formats and Binary Files

**Code:** [Curs2](Data_Management_and_Storage_with_Python/Curs2/)

#### Exercise 01 — Random User — JSON

**Code:** [Random User — JSON](Data_Management_and_Storage_with_Python/Curs2/01_random_user.py)

Deserialize JSON, navigate nested dictionaries and lists, format names according to gender.

#### Exercise 02 — Random User — CSV

**Code:** [Random User — CSV](Data_Management_and_Storage_with_Python/Curs2/02_random_user_csv.py)

Parse CSV responses with csv.DictReader.

#### Exercise 03 — Random User — XML

**Code:** [Random User — XML](Data_Management_and_Storage_with_Python/Curs2/03_random_user_XML.py)

Parse XML and extract nested elements with ElementTree.

#### Exercise 04 — Image download

**Code:** [Image download](Data_Management_and_Storage_with_Python/Curs2/04_download_image.py)

Retrieve binary content and save JPEG files.

#### Exercise 05 — Random User — YAML

**Code:** [Random User — YAML](Data_Management_and_Storage_with_Python/Curs2/05_random_user_yaml.py)

Deserialize YAML with PyYAML.

#### Exercise 06 — Dad Joke — JSON

**Code:** [Dad Joke — JSON](Data_Management_and_Storage_with_Python/Curs2/06_dad_joke_json.py)

HTTP Accept headers and JSON content negotiation.

#### Exercise 07 — Dad Joke — Search and image download

**Code:** [Dad Joke — Search and image download](Data_Management_and_Storage_with_Python/Curs2/07_dad_joke_search.py)

Keyword searches, query parameters, joke ID extraction and PNG downloads.

### Course 3 (Live) — Public REST APIs and Time-Series Data

**Session date:** 8 December 2026.

#### Exercise 01 — Nationalize API

Queries the Nationalize API for the name Radu, extracts country codes and probabilities from a JSON response and formats the probabilities as percentages.

**Skills:** GET requests, nested dictionaries, lists, iteration and numeric formatting.

#### Exercise 02 — Random Dog Images

Retrieves a random dog image URL from Dog CEO, downloads its binary content and saves a JPEG using a timestamp-based filename. Repeated runs normally create separate files; the random service can return an image seen before.

**Skills:** chained HTTP requests, JSON extraction, binary file I/O, context managers and datetime-based filenames.

#### Exercise 03 — Binance Market Data

Retrieves the latest available ETHUSDT ticker price from the public Binance Spot API, converts the price string to a number and displays a formatted value in USDT. This exercise reads market data only and does not execute trades.

**Skills:** public market-data APIs, query parameters, JSON extraction and numeric conversion.

#### Exercise 04 — Current Weather in Bucharest

Queries Open-Meteo using geographic coordinates and extracts the current model-based air temperature at two metres above ground.

**Skills:** geographic parameters, nested JSON objects and weather-data retrieval.

#### Exercise 04.1 — Extended Weather Data (±12 Hours)

Requests 12 past hourly temperatures, the current hourly value and 12 future hourly temperatures for Bucharest. Processes paired timestamp and temperature lists and formats a chronological report using the Europe/Bucharest time zone. The current temperature is also displayed separately.

**Skills:** time-series data, time-zone parameters, list indexing, range-based iteration and formatted output.

### Course 4 (Live) — HTTP Requests, HTML and Image Processing

**Session date:** 10 December 2026.

Reviews command-line HTTP requests with `curl` and introduces HTML structure, lists, image embedding and the generation of local HTML documents from Python and public API responses.

#### Exercise 01 — DiceBear Avatar API

**Script:** `01_avatar.py` · **Outputs:** `avatar.svg`, `avatar.png`

Requests the same personalized avatar using the DiceBear API with a fixed seed and saves the responses locally in SVG and PNG formats.

**Skills:** HTTP GET, binary file I/O, context managers, URL parameters, vector and raster images.

#### Exercise 02 — HTML Unordered List

**File:** `02_unordered_list.html`

Creates a static HTML document presenting three facts about Python using a heading and an unordered list.

**Skills:** HTML document structure, headings, `ul` and `li` elements.

#### Exercise 03 — HTML Ordered List and Brand Logos

**Script:** `03_ordered_list_brands.py` · **Output:** `03_ordered_list_brands.html`

Generates an HTML document containing an ordered list of Adidas, Nike and Puma, with descriptive paragraphs and image references to Logotypes.dev. The logo endpoints need to be verified locally before successful rendering can be confirmed.

**Skills:** Python text-file generation, HTML `ol`, `li`, `p` and `img` elements, external image URLs.

#### Exercise 04 — Cat Facts API

**Script:** `04_cat_facts.py` · **Output:** `04_cat_facts.html`

Retrieves three distinct cat facts from Cat Facts API, checks HTTP status, parses JSON and avoids duplicate facts within each run. Generates a local HTML document displaying the facts in `h1`, `h2` and `h3` headings. Running the script again refreshes the document with newly requested facts.

**Skills:** HTTP requests, status validation, JSON parsing, loops, list membership, f-strings, UTF-8 file writing and dynamic HTML generation.

### Practical API Integration

The Random User exercises demonstrate how equivalent user information can be processed using JSON, CSV, XML and YAML. The Dad Joke exercises introduce content negotiation, keyword-based searches and downloading images associated with API results. Live Session 3 extends these techniques to probabilistic name data, dynamic image downloads, public market prices and hourly weather data. Live Session 4 connects API responses and binary assets with static and dynamically generated HTML documents.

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
| `datetime` | Timestamp-based filenames |
| Time-series data | Hourly historical and forecast weather processing |
| HTML5 | Static and dynamically generated documents |
| SVG and PNG | Vector and raster image formats |
| `curl` | Command-line HTTP requests |

**External services:** [Random User API](https://randomuser.me/), [Dad Joke API](https://icanhazdadjoke.com/api), [HTTPBin](https://httpbin.org/), Country.io, [Nationalize](https://nationalize.io/), [Dog CEO](https://dog.ceo/dog-api/), [Binance Spot API](https://github.com/binance/binance-spot-api-docs/blob/master/rest-api.md), [Open-Meteo](https://open-meteo.com/en/docs), [DiceBear](https://dicebear.com/), [Logotypes.dev](https://logotypes.dev/) and [Cat Facts API](https://catfact.ninja/).

```bash
python3 -m pip install requests pyyaml
cd Data_Management_and_Storage_with_Python/Curs2
python3 01_random_user.py
python3 07_dad_joke_search.py
```

API exercises require an internet connection and working external endpoints. Run the first-session notebooks in a Jupyter-compatible environment with their companion files in the same directory. API response formats may change over time. For Live Session 4, run the Python scripts from their exercise directory and open the generated HTML files in a browser.

**Skills practiced:** HTTP GET, status codes, headers, query parameters, serialization, deserialization, structured data extraction, dictionary transformations, multi-source data integration, text/binary file handling, time-series processing and HTML generation.

**Why it matters:** These exercises establish a practical foundation for data ingestion, system integrations, IT Operations automation, DevOps workflows and future AI data-processing applications.

### Homework and Final Project

Not yet documented in the repository. This module is in progress.

---

## Running projects locally

**Requirements:** Python 3 and Git. Earlier exercises primarily use the standard library. The data management module additionally requires Requests and PyYAML; notebooks require a Jupyter-compatible environment. A web browser is needed to inspect HTML output.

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

**Tools:** Python 3, VS Code, Jupyter Notebook, Git, GitHub, macOS Terminal, curl and a web browser.

**Topics:** data types, conditions, loops, string processing, functions, dictionaries, sets, modules, classes, inheritance, abstraction, encapsulation, polymorphism, exceptions, unittest, HTTP APIs, JSON, CSV, XML, YAML, file persistence, timestamp-based filenames, time-series data, HTML5 and dynamic HTML generation.

## Learning timeline

- **Python fundamentals:** Four incremental homework assignments and Customer & Purchase Analytics.
- **OOP and data structures:** Four assignments and the multi-module Advanced Online Sales System.
- **Git and GitHub:** Practical version control exercises and Lotto 6/49.
- **Data management and storage:** File handling, REST API integration, structured data processing, binary file management, public market and weather data retrieval, and dynamic HTML generation.

This portfolio is updated as additional courses, exercises and projects are completed.

## Author

**Radu-Gabriel Iamandache**  
IT Operations & Digital Channels Support | Python & AI Engineering Learner  
[GitHub profile](https://github.com/raduiamandache)
