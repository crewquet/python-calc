from decimal import Context, Decimal, ROUND_HALF_UP
import math
import re



class Calculator:

    
    SIMPLE_OPERATORS = ["+", "-", "*", "/", "^"]

    vars = {
        "e": Decimal(math.e),
        "pi": Decimal(math.pi),
        "tau": Decimal(math.tau),
        "Infinity": Decimal("Inf"),
        "Inf": Decimal("Inf"),
        "phi": (Decimal("1") + Decimal(math.sqrt(Decimal(5))))/2,
        "silver_ratio": Decimal("1") + Decimal(math.sqrt(Decimal(2)))
    }
    functions = {
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "arcsin": math.asin,
        "arccos": math.acos,
        "arctan": math.atan,
        "abs": abs,
        "round": lambda x, ndigits = Decimal("0"): x.quantize(Decimal(f'1E-{ndigits}'), rounding= ROUND_HALF_UP),
        "ln": lambda x: math.log(x),
        "log": lambda x, base = 10: math.log(x, base),
        "sqrt": lambda x: x.sqrt(),
        "cbrt": math.cbrt,
        "exp": lambda x: x.exp(),
        "ceil": math.ceil,
    }

    def __init__(self):
        self._characters_proccessed = 0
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
            "sin": math.sin,
            "cos": math.cos,
            "tan": math.tan,
            "arcsin": math.asin,
            "arccos": math.acos,
            "arctan": math.atan,
            "abs": self.context.abs,
            "round": lambda x, ndigits = Decimal("0"): x.quantize(Decimal(f'1E-{ndigits}'), rounding= ROUND_HALF_UP),
            "ln": self.context.ln,
            "log": lambda x, base = 10: math.log(x, base),
            "sqrt": self.context.sqrt,
            "cbrt": math.cbrt,
            "exp": self.context.exp,
            "ceil": math.ceil,
            "quantize": self.context.quantize,
            "remainder": self.context.remainder,
            "pow": self.context.power,
            "power": self.context.power,
        }

    def _parseVariables(self, tokens: list) -> list:
        return [self.vars[token] if token in self.vars.keys() else token for token in tokens]

    def _parseFunctions(self, tokens: list) -> list:
        newTokens = []
        i = 0
        while i < len(tokens):
            if tokens[i] in self.functions.keys():
                nextToken = tokens[i+1] if type(tokens[i+1]) is tuple else (tokens[i+1],)
                newTokens.append(self.functions[tokens[i]](*nextToken))
                i+=1
            else:
                newTokens.append(tokens[i])
            i+=1
        return newTokens
    def _evaluateTokens(self, tokens: list) -> list:
        output = self._parseVariables(tokens)
        output = self._parseFunctions(output)
        return output


    def evaluate(self, line: str, reset = True) -> Decimal:
        equalSignCount = len([i for i, c in enumerate(line) if c == "="])
        if equalSignCount > 1:
            raise SyntaxError("An expression may contain only 1 equals sign")
        if equalSignCount == 1:
            assignmentItems = line.split("=")
            functionAssignment = re.search(r"([A-z_]+)\w*+\((.*)\)", line)
            if functionAssignment:
                raise SyntaxError("Custom Functions are not supported at this time")
            else:
                newVar = self.evaluate(assignmentItems[1])
                self.vars[assignmentItems[0]] = newVar
                return newVar

                
        tokens = []
        currentTokenType = None
        currentToken = []
        # tokenWorkbench: dict[str | None, list[str]] = {"type": None, "token": []}
        if reset:
            self._characters_proccessed = 0
        def push():
            nonlocal currentTokenType
            nonlocal currentToken
            if currentTokenType == "Number":
                tokens.append(Decimal("".join(currentToken)))
                currentTokenType = None
                currentToken = []
                return
            if currentTokenType == "Operator":
                tokens.append("".join(currentToken))
                currentTokenType = None
                currentToken = []
                return
            if currentTokenType == "String":
                tokens.append("".join(currentToken))
                currentTokenType = None
                currentToken = []
                return

        def _possibleTypes(character: str) -> str:
            if character.isnumeric() or character == ".":
                return "Number"
            if character in self.SIMPLE_OPERATORS:
                return "Operator"
            if character.isalpha():
                return "String"
            if character == "_":
                if currentTokenType is None: raise ValueError("Underscore must come after a number or string")
                return currentTokenType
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
                return self._evaluateTokens(tokens)
            if character == "(":
                self._characters_proccessed += 1
                push()
                tokens.append(self.evaluate(line, reset=False))
                continue
            if currentTokenType is not None and _possibleTypes(character) != currentTokenType:
                push()
            if _possibleTypes(character) == "Operator":
                self._characters_proccessed += 1
                currentTokenType = "Operator"
                currentToken.append(character)
                continue
            if _possibleTypes(character) == "Number":
                self._characters_proccessed += 1
                currentTokenType = "Number"
                currentToken.append(character)
                continue
            if _possibleTypes(character) == "String":
                self._characters_proccessed += 1
                currentTokenType = "String"
                currentToken.append(character)
                continue

        if currentToken: push()


            


        return self._evaluateTokens(tokens)
    

if __name__ == "__main__":
    c = Calculator()
    print(f"{c.evaluate(input("Enter an equation: "))}")
    print(f"{c.vars=}")


    