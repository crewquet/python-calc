import re
class Calculator:
    _characters_proccessed = 0

    def _evaluateTokens(self, tokens):
        self._characters_proccessed = 0
        
        def parse_expression():
            result = parse_term()
            
            while self._characters_proccessed < len(tokens):
                operator = tokens[self._characters_proccessed]
                
                if operator == "+":
                    self._characters_proccessed += 1
                    result += parse_term()
                elif operator == "-":
                    self._characters_proccessed += 1
                    result -= parse_term()
                else:
                    break
            return result
        
        def parse_term():
            result = parse_factor()
            
            while self._characters_proccessed < len(tokens):
                operator = tokens[self._characters_proccessed]
                
                if operator == "*":
                    self._characters_proccessed += 1
                    result *= parse_factor()
                elif operator == "/":
                    self._characters_proccessed += 1
                    divisor = parse_factor()
                    
                    if divisor == 0:
                        raise ZeroDivisionError("Cannot divide by zero.")
                    
                    result /= divisor
                    
                else:
                    break
            return result
        
        def parse_factor():
            token = tokens[self._characters_proccessed]
            if token == "(":
                self._characters_proccessed += 1
                result = parse_expression()

                if tokens[self._characters_proccessed] != ")":
                    raise ValueError("Missing closing parenthesis.")

                self._characters_proccessed += 1
                return result

            if token == "-":
                self._characters_proccessed += 1
                return -parse_factor()

            self._characters_proccessed += 1
            return float(token)
                        
        result = parse_expression()

        if self._characters_proccessed != len(tokens):
            raise ValueError("Invalid expression.")

        return result


    def evaluate(self, line):
         # Find numbers, operators, and parentheses
        tokens = re.findall(r"\d+(?:\.\d+)?|[()+\-*/]", line.replace(" ", ""))

        if not tokens:
            raise ValueError("Please enter a calculation.")
        return self._evaluateTokens(tokens)
    

if __name__ == "__main__":
    c = Calculator()
    enter_calculation = c.evaluate(input("Enter your calculation here: "))
    print(f"{enter_calculation}")