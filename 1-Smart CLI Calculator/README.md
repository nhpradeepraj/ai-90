Project Title: Smart CLI Calculator
--------------


Project Overview: A command-line calculator developed in Python using moduar architecture.
----------------  The application demonstrates input validation, business logic separation, 
                  loggin, exception handling and unit testing.


Features:
---------
- Addition
- Subtraction
- Multiplication
- Division
- Logging
- Unit Testing
- Exception Hanlding
- Input validation


Project Structure:
-----------------
1-Smart CLI Calculator/
│
├── calculator.py
├── operations.py
├── validator.py
├── logger_config.py
├── tests/
│   |__ test_operations.py
├── logs/
│   |__ app.log 
├── README.md
├── requirements.txt
└── .gitignore


Prerequisites:
-------------
Python 3.11+
pytest


How to Run?
-------------
python calculator.py


How to Test?
-------------
python -m pytest


Sample Output:
--------------
===== Smart CLI Calculator =====

1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Exit

Select Menu Choice: 1

Enter First Number: 10
Enter Second Number: 20

Result: 30.0


--------------------------------------------------------------------------------
Business Need:
----------------
The operations team frequently performs quick arithmetic calculations during daily work. Existing tools are inconsistent and do not provide proper input validation or logging.

The company requires a lightweight command-line calculator that is reliable, easy to maintain, and extensible.

----------------
Project Objective
----------------
Develop a menu-driven calculator application that:

Performs arithmetic operations.
Prevents invalid user input.
Records application activity using logs.
Can be extended with additional mathematical functions.


Future Improvements:
-------------------
-Add calculation history
-Support scientific calculations
-Export history to CSV
-GUI version
-REST API version

