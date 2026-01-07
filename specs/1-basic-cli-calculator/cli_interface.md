# CLI Interface Definition for Basic CLI Calculator

## Input Format

The calculator will accept input in **infix notation**. The user will enter an expression consisting of a number, an operator, and another number, separated by spaces. For example: `2 + 3`, `-5 * 1.5`, `10 / 2`.

## Supported Operators

-   `+`: Addition
-   `-`: Subtraction
-   `*`: Multiplication
-   `/`: Division

## Input Validation

-   The system will validate that the input consists of two numbers and one operator.
-   It will check if the numbers are valid numeric types (integers or floats).
-   It will detect division by zero.

## Output Format

-   **Successful Calculation**: The result of the calculation will be printed to standard output. The output will be a float.
    Example: `5.0`

-   **Error Handling**: If an error occurs (e.g., division by zero, invalid input), an error message will be printed to standard error.
    Example (Division by Zero): `Error: Division by zero is not allowed.`
    Example (Invalid Input): `Error: Invalid input. Please enter numbers and operators in the format 'number operator number'.`
