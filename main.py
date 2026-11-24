from decimal import Decimal

class Calculator:
    _characters_proccessed = 0

    def _evaluateTokens(self, tokens) -> Decimal:
        pass


    def evaluate(self, line: str, reset = True) -> Decimal:
        tokens = []
        tokenWorkbench = {"type": None, "token": []}
        def push():
            if tokenWorkbench.type == "Number":
                tokens.append(Decimal(str(tokenWorkbench.token)))
        return self._evaluateTokens(tokens)
    

if __name__ == "__main__":
    c = Calculator()
    print(f"{c.evaluate(input())}")


    