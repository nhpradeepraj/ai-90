"""
Business logic for Smart CLI calculator.
This module contains reusable mathematical operations.
"""
import logging

def add(first_number:float, second_number:float) -> float:
    """
    Returns the sum of two numbers.
    """
    return first_number+second_number

def subtract(first_number:float, second_number:float) -> float:
    """
    Returns the difference between 2 numbers.
    """
    return first_number-second_number

def multiply(first_number:float, second_number:float) -> float:
    """
    Returns the product of 2 numbers.
    """
    return first_number*second_number

def divide(first_number:float, second_number:float) -> float:
    """
    Returns the division by a numbers.
    """
    try:
        result = first_number/second_number
        return result
    except ZeroDivisionError:
        logging.error("Attempted division by zero.")
        return None