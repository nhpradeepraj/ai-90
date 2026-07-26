"""
Entry point for the Smart CLI Calculator.

This module acts as the application's orchestrator. It coordinates
the execution flow by interacting with the validator and operations modules.
"""
from validator import validate_menu_choice, validate_number
from operations import add, subtract, multiply, divide
import logger_config
import logging

def show_menu():
    """
    Display the calculator menu.
    """
    print("\n===== Smart CLI Calculator =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")


def get_menu_choice():
    '''
    This function is responsible to get menu choice from user.
    '''
    selected_menu_choice = input("Select Menu Choice:")
    return selected_menu_choice


def get_numbers():
    '''
    This function is responsible to get required numbers to perform operations on selected choice.
    '''
    first_number = input("Enter First Number:")
    second_number = input("Enter Second Number:")
    return first_number, second_number


def perform_operations(choice:int, number1:float, number2:float):
    '''
    This function is responsible to execute business logic.
    '''
    if choice==1:
        return  add(number1, number2)
    elif choice==2:
        return  subtract(number1, number2)
    elif choice==3:
        return  multiply(number1, number2)
    elif choice==4:
       return  divide(number1, number2)


def display_result(result):
    '''
    This function is responsible to display the final result
    '''
    print(f"Result: {result}")


def main():
    while True:
        show_menu()
        choice = get_menu_choice()
        is_valid = validate_menu_choice(choice)
        if not is_valid:
            print("Invalid Menu Choice")
            continue
        choice = int(choice)

        if int(choice) == 5:
            print("Thank you for using Smart CLI Calculator.")
            break 
        #Guard Clause - It reduces unnecessary nesting as per program flow.
        number1, number2 = get_numbers()
        validate_number1 = validate_number(number1)
        if validate_number1 is None:
            print("Invalid First Number")
            continue
        validate_number2 = validate_number(number2)
        if validate_number2 is None:
            print("Invalid Second Number")
            continue
        result = perform_operations(choice, validate_number1, validate_number2)
        if result is None:
            print("Cannot divide by zero.")
            continue

        display_result(result)
        logging.info(f"Choice={choice}, Number1={validate_number1}, Number2={validate_number2}, Result={result}")

#This maintains modularity if this calculator is imported.
print(__name__)
print(perform_operations.__name__)
if __name__ == "__main__":
    main()