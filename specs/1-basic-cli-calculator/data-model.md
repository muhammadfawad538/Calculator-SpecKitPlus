# Data Model for Basic CLI Calculator

## Entities

### InputExpression
Represents a user's input expression to be evaluated.

-   `expression_string` (string): The raw input string from the user (e.g., "2 + 3", "-5 * 1.5").

### CalculationResult
Represents the outcome of a calculation.

-   `value` (float or None): The numerical result of the calculation. `None` if an error occurred.
-   `error_message` (string or None): A message describing the error if the calculation failed (e.g., "Division by zero", "Invalid input"). `None` if the calculation was successful.
