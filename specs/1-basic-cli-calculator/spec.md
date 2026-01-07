# Feature: Basic CLI Calculator

## User Story
As a user, I want a basic command-line calculator that can perform arithmetic operations, handle decimals, zeros, negative numbers, and invalid inputs, so that I can perform simple calculations.

## Functional Requirements

1.  **Input Handling**: The calculator must accept user input for calculations.
2.  **Operation Support**: The calculator must support addition, subtraction, multiplication, and division.
3.  **Decimal Handling**: Calculations involving decimal numbers must be supported.
4.  **Division by Zero**: The calculator must gracefully handle division by zero errors, providing an informative message to the user.
5.  **Negative Numbers**: The calculator must correctly handle negative numbers in operations.
6.  **Invalid Input**: The calculator must detect and inform the user about invalid inputs (e.g., non-numeric values where numbers are expected, invalid operation symbols).
7.  **Output**: The result of the calculation must be displayed to the user.

## Success Criteria

1.  **Accurate Calculations**: All basic arithmetic operations (addition, subtraction, multiplication, division) with integers, decimals, and negative numbers produce correct results.
2.  **Error Handling**: Division by zero and invalid input scenarios are handled with clear, user-friendly error messages.
3.  **User Experience**: The calculator provides a simple and intuitive command-line interface.
4.  **Input Validation**: The system correctly identifies and rejects inputs that are not valid numbers or operations.

## Assumptions

- The calculator will operate on two numbers at a time for binary operations.
- Standard order of operations (PEMDAS/BODMAS) will not be implemented in this basic version; operations will be performed sequentially as entered or based on simple two-number inputs.

## [NEEDS CLARIFICATION: Input format for operations]

**Context**: The calculator needs to understand how the user will input operations and numbers (e.g., '2 + 3', '+ 2 3', '2,+,3').

**What we need to know**: What is the expected input format for operations and numbers?

**Suggested Answers**:

| Option | Answer | Implications |
|--------|--------|--------------|
| A      | Infix notation (e.g., `2 + 3`) | Requires parsing of operators and operands, and potentially handling order of operations if complex expressions are allowed. |
| B      | Prefix notation (e.g., `+ 2 3`) | Simpler to parse for basic operations, but less intuitive for some users. |
| C      | User enters numbers and operator separately (e.g., enter first number, then operator, then second number) | More interactive, but requires multiple input prompts. |