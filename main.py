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
    def __init__(self):
        # Keeps track of which token we are currently reading
        self.current_token = 0
        
    def evaluate(self, line):        
        # Converts the input string into numbers and operators
        tokens = self._tokenize(line)
        
        # Start reading from the first token
        self.current_token = 0
        
        # Begin the recursive Calculation
        answer = self._parse_expression(tokens)
        
        # If tokens are left over, the calculation was invalid
        if self.current_token != len(tokens):
            raise ValueError("Invalid calculation")

        return answer
    
    def _tokenize(self, line):
        # Breaks the input into smaller pieces called tokens
        """
        Example:
        "2 + 3 * 4" becomes:
        [2, "+", 3, "*", 4]
        """
        tokens = []
        index = 0
        
        #Continue until we reach the end of the input
        while index < len(line):
            character = line[index]
            
            #Ignore spaces
            if character.isspace():
                index += 1
            
            #Checks if the current character starts with a number
            elif character.isdigit() or character == ".":
                number = ""
                decimal_points = 0
            
                #Continue collecting digits for this number
                while (index < len(line) and (line[index].isdigit() or line[index] == ".")):
                    if line[index] == ".":
                        decimal_points += 1
                    number += line[index]
                    index += 1
                # A number cannot contain more than one decimal point
                if decimal_points > 1 or number == ".":
                    raise ValueError("Invalid number")

                # Store the number as either an integer or a float
                if "." in number:
                    tokens.append(float(number))
                else:
                    tokens.append(int(number))
            #Stores valid operators and parentheses
            elif character in "+-*/^()":
                tokens.append(character)
                index += 1
            #Reject unknown characters
            else:
                raise ValueError(f"Invalid Character: {character}")
            
        return tokens 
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
        return self._parse_power(tokens)
    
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
        # Handles basic values and parentheses.
        # Examples: (2 + 3)
        if self.current_token >= len(tokens):
            raise ValueError("Expected a number or parentheses")
        token = tokens[self.current_token]
        
        # If we find an opening parenthesis
        if token == "(":
            # Move past the opening parenthesis
            self.current_token += 1

            # Recursively calculate everything inside parentheses
            result = self._parse_expression(tokens)

            # Make sure a closing parenthesis exists
            if (
                self.current_token >= len(tokens)
                or tokens[self.current_token] != ")"
            ):
                raise ValueError("Missing closing parenthesis")

            # Move past the closing parenthesis
            self.current_token += 1

            return result

        # If the token is a number, return it
        if isinstance(token, (int, float)):
            self.current_token += 1
            return token

        # Anything else is invalid
        raise ValueError(f"Unexpected token: {token}")

if __name__ == "__main__":
    c = Calculator()
    try:
        # Enter your calculation and evaluate it
        enter_calculation = c.evaluate(input("Enter your calculation here: "))
        print(f"{enter_calculation}")
    except (ValueError, ZeroDivisionError) as error:
        # Display an error instead of crashing
        print(f"Error: {error}")