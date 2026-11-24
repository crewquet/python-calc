from decimal import Decimal

class Calculator:
    
    SIMPLE_OPERATORS = ["+", "-", "*", "/", "^"]

    def __init__(self):
        self._characters_proccessed = 0
    def _evaluateTokens(self, tokens: list) -> list:
        return tokens


    def evaluate(self, line: str, reset = True) -> Decimal:
        tokens = []
        tokenWorkbench: dict[str | None, list[str]] = {"type": None, "token": []}
        if reset:
            self._characters_proccessed = 0
        def push():
            nonlocal tokenWorkbench
            if tokenWorkbench["type"] == "Number":
                tokens.append(Decimal("".join(tokenWorkbench["token"])))
                tokenWorkbench = {"type": None, "token": []}
                return
            if tokenWorkbench["type"] == "Operator":
                tokens.append("".join(tokenWorkbench["token"]))
                tokenWorkbench = {"type": None, "token": []}
                return
            if tokenWorkbench["type"] == "String":
                tokens.append("".join(tokenWorkbench["token"]))
                tokenWorkbench = {"type": None, "token": []}
                return

        def _possibleTypes(character: str) -> str:
            if character.isnumeric() or character == ".":
                return "Number"
            if character in self.SIMPLE_OPERATORS:
                return "Operator"
            if character.isalpha():
                return "String"
            if character == "_":
                if tokenWorkbench["type"] is None: raise ValueError("Underscore must come after a number or string")
                return tokenWorkbench["type"]


        while self._characters_proccessed < len(line):
            character = line[self._characters_proccessed]
            if character == ")":
                self._characters_proccessed += 1
                if tokenWorkbench["token"]: push()
                return self._evaluateTokens(tokens)
            if character == "(":
                self._characters_proccessed += 1
                if tokenWorkbench["token"]: push()
                tokens.append(self.evaluate(line, reset=False))
                continue
            if tokenWorkbench["type"] is not None and _possibleTypes(character) != tokenWorkbench["type"]:
                push()
            if _possibleTypes(character) == "Operator":
                self._characters_proccessed += 1
                tokenWorkbench["type"] = "Operator"
                tokenWorkbench["token"].append(character)
                continue
            if _possibleTypes(character) == "Number":
                self._characters_proccessed += 1
                tokenWorkbench["type"] = "Number"
                tokenWorkbench["token"].append(character)
                continue
            if _possibleTypes(character) == "String":
                self._characters_proccessed += 1
                tokenWorkbench["type"] = "String"
                tokenWorkbench["token"].append(character)
                continue

        if tokenWorkbench["token"]: push()


            


        return self._evaluateTokens(tokens)
    

if __name__ == "__main__":
    c = Calculator()
    print(f"{c.evaluate(input("Enter an equation: "))}")


    