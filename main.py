from decimal import Decimal

class Calculator:
    _characters_proccessed = 0
    SIMPLE_OPERATORS = ["+", "-", "*", "/"]

    def _evaluateTokens(self, tokens) -> Decimal:
        pass


    def evaluate(self, line: str, reset = True) -> Decimal:
        tokens = []
        tokenWorkbench = {"type": None, "token": []}
        if reset:
            self._characters_proccessed = 0
        def push():
            nonlocal tokenWorkbench
            if tokenWorkbench.type == "Number":
                tokens.append(Decimal(str(tokenWorkbench["token"])))
                tokenWorkbench = {"type": None, "token": []}
                return
            if tokenWorkbench.type == "Operator":
                tokens.append(str(tokenWorkbench["token"]))
                tokenWorkbench = {"type": None, "token": []}
                return
            if tokenWorkbench.type == "String":
                tokens.append(str(tokenWorkbench["token"]))
                tokenWorkbench = {"type": None, "token": []}
                return

        while self._characters_proccessed < len(line):
            character = line[self._characters_proccessed]
            if character == ")":
                self._characters_proccessed += 1
                return self._evaluateTokens(tokens)
            if character == "(":
                self._characters_proccessed += 1
                tokens.append(self.evaluate(line, reset=False))
            if character in self.SIMPLE_OPERATORS:
                tokenWorkbench["type"]
            


        return self._evaluateTokens(tokens)
    

if __name__ == "__main__":
    c = Calculator()
    print(f"{c.evaluate(input())}")


    