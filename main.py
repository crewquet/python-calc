from decimal import Context, Decimal, ROUND_HALF_UP
import math
import re

"""
-- Summary of how the Calculator Class works --
Example: (9 + 12 + (6 / 3) ^ 7)
1) __init__() - Initalizes current_token to 0, which keeps track of which
                token the calcualtor is reading
2) evaluate() - Recieves the calculation, tokenizes it, starts the recursive calculation,
                and returns the answer.
3) _tokenize() - Separates the input into numbers, operators, and parentheses
4) _parse_expression() - Handles addition and subtraction. 
                         It calls _parse_term() first so multiplication and division happen before addition and subtraction.
5) _parse_term() - Handles multiplication and division. 
                  It calls _parse_factor() for each number or part of the expression.
6) _parse_factor() - Handles positive and negative signs. It then calls _parse_power().
7) _parse_power() - Handles exponents. It calls _parse_primary() to get the value before the exponent.
8) _parse_primary() - Handles numbers and parentheses. If it finds parentheses, it recursively calls _parse_expression() to calculate the contents.
9) Recursive calls

"""
class Calculator:

    
    SIMPLE_OPERATORS = ["+", "-", "*", "/", "^"]

    
    def __init__(self):
        self._characters_proccessed = 0
        self.current_token = 0
        self.context = Context()
        self.vars = {
            "e": Decimal(math.e),
            "pi": Decimal(math.pi),
            "tau": Decimal(math.tau),
            "Infinity": Decimal("Inf"),
            "Inf": Decimal("Inf"),
            "phi": (Decimal("1") + Decimal(math.sqrt(Decimal(5))))/2,
            "silver_ratio": Decimal("1") + Decimal(math.sqrt(Decimal(2)))
        }
        self.functions = {
            "sin": lambda x : self._decimal_math(math.sin, x),
            "cos": lambda x : self._decimal_math(math.cos, x),
            "tan": lambda x : self._decimal_math(math.tan, x),
            "arcsin": lambda x: self._decimal_math(math.asin, x),
            "arccos": lambda x: self._decimal_math(math.acos, x),
            "arctan": lambda x: self._decimal_math(math.atan, x),
            "abs": self.context.abs,
            "round": lambda x, ndigits=Decimal("0"):
                    x.quantize(
                        Decimal(f"1E-{int(ndigits)}"),
                        rounding=ROUND_HALF_UP
                    ),
            "ln": self.context.ln,
            "log": lambda x, base=10: Decimal(str(math.log(float(x), float(base)))),
            "sqrt": self.context.sqrt,
            "cbrt": lambda x: Decimal(str(math.cbrt(float(x)))),
            "exp": self.context.exp,
            "ceil": lambda x: Decimal(math.ceil(x)),
            "quantize": self.context.quantize,
            "remainder": self.context.remainder,
            "pow": self.context.power,
            "power": self.context.power,
        }

    # Decimal Math
    def _decimal_math(self, function, value):
        return Decimal(str(function(float(value))))
    
    def _parse_variables(self, tokens: list) -> list:
        return [self.vars[token] if token in self.vars.keys() else token for token in tokens]

    def _parse_functions(self, tokens: list) -> list:
        new_tokens = []
        i = 0
        while i < len(tokens):
            if tokens[i] in self.functions.keys():
                nextToken = tokens[i+1] if type(tokens[i+1]) is tuple else (tokens[i+1],)
                new_tokens.append(self.functions[tokens[i]](*nextToken))
                i+=1
            else:
                new_tokens.append(tokens[i])
            i+=1
        return new_tokens
    
    def _evaluate_tokens(self, tokens: list) -> tuple | Decimal:
        output = tuple(tokens)
        output = self._parse_variables(output)
        output = self._parse_functions(output)
        self.current_token = 0
        return self._parse_expression(output)

    def _parse_expression(self, tokens):
        """
        Handles addition and subtraction.

        Addition and subtraction have the lowest priority,
        so this method is called first.
        """
        # First calculate multiplication, division, etc. before the addition and subtraction
        result = self._parse_term(tokens)
        # Look for addition or subtraction
        while self.current_token < len(tokens):
            operator = tokens[self.current_token]

            if operator == "+":
                # Move past the plus sign
                self.current_token += 1

                # Add the next term
                result += self._parse_term(tokens)

            elif operator == "-":
                # Move past the minus sign
                self.current_token += 1

                # Subtract the next term
                result -= self._parse_term(tokens)

            else:
                # Stop when the next token is not + or -
                break

        return result
    
    
    def _parse_term(self, tokens):
        """
        Handles multiplication and division.
        These have higher priority than addition and subtraction
        """
        
        # Parse the first number or factor
        result = self._parse_factor(tokens)
        
        #Continue looking for * or /
        while self.current_token < len(tokens):
            operator = tokens[self.current_token]

            if operator == "*":
                # Move past the multiplication sign
                self.current_token += 1

                # Multiply by the next factor
                result *= self._parse_factor(tokens)

            elif operator == "/":
                # Move past the division sign
                self.current_token += 1

                # Find the number we are dividing by
                divisor = self._parse_factor(tokens)

                # Prevent division by zero
                if divisor == 0:
                    raise ZeroDivisionError("Cannot divide by zero")

                result /= divisor

            else:
                # Stop if the next token is not * or /
                break

        return result
    
    def _parse_factor(self, tokens):
        #Handles positive and negative numbers.
        if self.current_token >= len(tokens):
            raise ValueError("Expected a number")
        token = tokens[self.current_token]
        
        # Positive sign: +5
        if token == "+":
            self.current_token += 1
            return self._parse_factor(tokens)

        # Negative sign: -5
        if token == "-":
            self.current_token += 1
            return -self._parse_factor(tokens)

        # If there is no sign, check for an exponent or number
        return self._parse_juxtaposition(tokens)
    def _parse_juxtaposition(self, tokens):
        result = self._parse_power(tokens)
        
        while self.current_token < len(tokens):
            token = tokens[self.current_token]
            
            if isinstance(token, (Decimal, int, float)):
                result *= self._parse_power(tokens)
            else:
                break

        return result
    def _parse_power(self, tokens):
        # Handles exponents.  EX: 2 ^ 3 = 8
        # Get the number on the left side of the exponent
        result = self._parse_primary(tokens)

        # Check if the next token is ^
        if (
            self.current_token < len(tokens)
            and tokens[self.current_token] == "^"
        ):
            # Move past the ^ symbol
            self.current_token += 1

            # Recursively calculate the exponent
            result **= self._parse_factor(tokens)

        return result

    def _parse_primary(self, tokens):
        if self.current_token >= len(tokens):
            raise ValueError("Expected a number")

        token = tokens[self.current_token]

        if isinstance(token, (Decimal, int, float)):
            self.current_token += 1
            return token

        raise ValueError(f"Invalid token: {token}")
    
    def evaluate(self, line: str, reset = True) -> Decimal:
        equal_sign_count = len([i for i, c in enumerate(line) if c == "="])
        if equal_sign_count > 1:
            raise SyntaxError("An expression may contain only 1 equals sign")
        if equal_sign_count == 1:
            assignment_items = line.split("=")
            function_assignment = re.search(r"([A-z_]+)\w*+\((.*)\)", line)
            if function_assignment:
                raise SyntaxError("Custom Functions are not supported at this time")
            else:
                new_var = self.evaluate(assignment_items[1])
                self.vars[assignment_items[0]] = new_var
                return new_var

                
        tokens = []
        current_token_type = None
        current_token = []
        # tokenWorkbench: dict[str | None, list[str]] = {"type": None, "token": []}
        if reset:
            self._characters_proccessed = 0
        def push():
            nonlocal current_token_type
            nonlocal current_token
            if current_token_type == "Number":
                tokens.append(Decimal("".join(current_token)))
                current_token_type = None
                current_token = []
                return
            if current_token_type == "Operator":
                tokens.append("".join(current_token))
                current_token_type = None
                current_token = []
                return
            if current_token_type == "String":
                tokens.append("".join(current_token))
                current_token_type = None
                current_token = []
                return

        def _possible_types(character: str) -> str:
            if character.isnumeric() or character == ".":
                return "Number"
            if character in self.SIMPLE_OPERATORS:
                return "Operator"
            if character.isalpha():
                return "String"
            if character == "_":
                if current_token_type is None: raise ValueError("Underscore must come after a number or string")
                return current_token_type
            raise ValueError("Invalid Character")


        while self._characters_proccessed < len(line):
            character = line[self._characters_proccessed]
            if character.isspace():
                self._characters_proccessed += 1
                push()
                continue
            if character == ",":
                self._characters_proccessed += 1
                push()
                tokens.append(",")
                continue
            if character == ")":
                self._characters_proccessed += 1
                push()
                return self._evaluate_tokens(tokens)
            if character == "(":
                self._characters_proccessed += 1
                push()
                tokens.append(self.evaluate(line, reset=False))
                continue
            if current_token_type is not None and _possible_types(character) != current_token_type:
                push()
            if _possible_types(character) == "Operator":
                self._characters_proccessed += 1
                current_token_type = "Operator"
                current_token.append(character)
                continue
            if _possible_types(character) == "Number":
                self._characters_proccessed += 1
                current_token_type = "Number"
                current_token.append(character)
                continue
            if _possible_types(character) == "String":
                self._characters_proccessed += 1
                current_token_type = "String"
                current_token.append(character)
                continue

        if current_token: push()


            


        return self._evaluate_tokens(tokens)
    

if __name__ == "__main__":
    c = Calculator()
    try:
        # Enter your calculation and evaluate it
        while True:
            enter_calculation = input('Enter your calculation here (or type "exit" to finish): ')
            if enter_calculation.lower() == "exit":
                break
            print(f"{c.evaluate(enter_calculation)}")
    except (ValueError, ZeroDivisionError) as error:
        # Display an error instead of crashing
        print(f"Error: {error}")