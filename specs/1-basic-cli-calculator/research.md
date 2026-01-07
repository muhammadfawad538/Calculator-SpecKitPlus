# Research for Basic CLI Calculator

## Input Format for Operations

**Decision**: Infix notation (e.g., `2 + 3`) will be used for input. This is a common and intuitive format for users interacting with calculators.

**Rationale**: Infix notation is widely understood and used in most programming languages and calculator interfaces, making it easy for users to adopt. It requires parsing of operators and operands, which is manageable for a basic calculator.

**Alternatives Considered**:
- Prefix notation (e.g., `+ 2 3`): While simpler to parse for basic operations, it is less intuitive for the average user compared to infix notation.
- Separate input prompts for numbers and operators: This would lead to a more interactive but potentially slower user experience, requiring multiple steps for each calculation.

**Assumptions**: The calculator will parse expressions based on the order of input rather than strict mathematical order of operations (PEMDAS/BODMAS) for this basic version. For example, `2 + 3 * 4` would be calculated as `(2 + 3) * 4 = 20`.