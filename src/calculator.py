# Basic CLI Calculator

This module handles the core logic for the calculator.

def parse_expression(expression: str) -> tuple[float, str, float] | tuple[None, str, None]:
    """Parses a user-provided expression string.

    Expects infix notation (e.g., "2 + 3").
    Returns a tuple of (operand1, operator, operand2) or (None, error_message, None) if parsing fails.
    """
    parts = expression.split()
    if len(parts) != 3:
        return None, "Invalid input format. Please use 'number operator number'.", None

    operand1_str, operator, operand2_str = parts

    try:
        operand1 = float(operand1_str)
        operand2 = float(operand2_str)
    except ValueError:
        return None, "Invalid number format. Please enter valid numbers.", None

    if operator not in ('+', '-', '*', '/') :
        return None, f"Invalid operator: {operator}. Supported operators are +, -, *, /.", None

    return operand1, operator, operand2

def validate_numbers(operand1: float | None, operand2: float | None) -> tuple[float, float] | tuple[None, str]:
    """Validates that the operands are valid numbers.

    Returns a tuple of (operand1, operand2) if valid, or (None, error_message) if invalid.
    """
    if operand1 is None or operand2 is None:
        return None, "Operands cannot be empty."
    return operand1, operand2

def perform_calculation(operand1: float, operator: str, operand2: float) -> tuple[float, str | None]:
    """Performs the calculation based on the operator.

    Returns a tuple of (result, error_message).
    """
    if operator == '+' :
        return operand1 + operand2, None
    elif operator == '-' :
        return operand1 - operand2, None
    elif operator == '*' :
        return operand1 * operand2, None
    elif operator == '/' :
        if operand2 == 0:
            return None, "Division by zero is not allowed."
        return operand1 / operand2, None
    else:
        # This case should ideally not be reached if parse_expression is working correctly
        return None, f"Unknown operator: {operator}"

def display_result(result: float | None, error_message: str | None):
    """Displays the calculation result or error message.
    """
    if error_message:
        print(f"Error: {error_message}")
    else:
        print(f"Result: {result}")
