"""
    Validation logic for smart CLI calculator
    This module contains validation on user inputs
"""

def validate_menu_choice(choice: str) -> bool:
    '''
    This function is responsible to validate user entered input.
    '''
    try:
        choice = int(choice)
        if choice in [1,2,3,4,5]:
            return True
        else:
            return False
    except ValueError:
        return False
    
def validate_number(user_input: str):
    '''
    This function is responsible to validate user entered number that is used for business.
    '''
    try:
        return float(user_input)
    except ValueError:
        return None