# Python Learning Portfolio

I am David Page, a Computer Science student at Southern New Hampshire University (SNHU). I am building my programming fundamentals while preparing for IT internships and an eventual career in software engineering.

## Projects

| Project | What I practiced |
| --- | --- |
| [Profit calculator](profit_calculator.py) | User input, numeric conversion, arithmetic and output |
| [Discount calculator](discount_calculator.py) | Conditional logic with `if`, `elif` and `else` |
| [Counting loop](while_loop.py) | `while` loops, comparisons and counters |
| [Inventory Management System V2](inventory_management_v2.py) | Dictionaries, adding/updating/deleting keys, `.items()`, `.values()` and `sum()` |
| [Business Calculator V2](business_calculator_v2.py) | Reusable functions, parameters, arguments, return values and function composition |
| [Crown & Roots Sales Calculator](sales_calculator.py) | Numeric input, revenue calculations, and exception handling with `try` and `except ValueError` |

## How to run

Use Python 3. Download or clone the repository, open a terminal in its folder, and run a file, for example:

```sh
python profit_calculator.py
```

These are beginner exercises developed during guided Python practice. The earlier calculators assume valid numeric input; the Day 9 sales calculator handles invalid numeric input.

### Inventory Management System V2 (Day 6)

A guided learning project that models a beard-care product inventory using a dictionary. It updates stock quantities, adds products, removes a discontinued item, displays current stock and calculates total units. It uses sample data in memory rather than a database or interactive interface.

```sh
python inventory_management_v2.py
```

Expected output:

```text
Beard Oil 75
Beard Balm 30
Beard Brush 25
Conditioner 15
Total Inventory: 145
```

### Business Calculator V2 (Day 7)

A guided learning project that calculates revenue and profit using two reusable Python functions. It passes arguments to functions, stores returned results, and uses the revenue result as an input to the profit calculation. This version uses fixed sample values for demonstration rather than interactive input.

```sh
python business_calculator_v2.py
```

Expected output:

```text
Revenue: 2000
Profit: 1350
```

### Crown & Roots Sales Calculator (Day 9)

An independently completed beginner project that asks for a quantity and unit price, calculates revenue, and catches invalid numeric input with `try` and `except ValueError` instead of crashing.

```sh
python sales_calculator.py
```

For a quantity of `50` and a price of `20`, the program displays:

```text
Revenue: 1000.0
```

If either input cannot be converted to the required number type, the program displays `Invalid input`. This learning version does not retry input or check for negative values.

## Learning goals

- Strengthen Python fundamentals and debugging skills.
- Practice functions and file handling, and reinforce lists and dictionaries.
- Build larger projects and practice Git and GitHub.
