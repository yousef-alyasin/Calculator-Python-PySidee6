import math
import re
from typing import Union


class CalculatorLogic:

    def __init__(self) -> None:
        self._expression: str = "0"
        self._should_reset: bool = False

    @property
    def expression(self) -> str:
        return self._expression

    def evaluate_simple(self, expression: str) -> float:
        expression = expression.replace(" ", "")
        
        tokens = re.findall(r'\d+\.?\d*|[+\-*/()]', expression)
        
        processed_tokens = []
        for i, token in enumerate(tokens):
            if token == '-' and (i == 0 or tokens[i-1] in '+-*/('):
                processed_tokens.append('u-')
            else:
                processed_tokens.append(token)

        values = []  
        ops = []     

        precedence = {'+': 1, '-': 1, '*': 2, '/': 2, 'u-': 3}

        def apply_op():
            if not ops:
                return
            op = ops.pop()
            
            if op == 'u-':
                if not values:
                    raise ValueError()
                values.append(-values.pop())
                return

            if len(values) < 2:
                raise ValueError()
                
            b = values.pop()
            a = values.pop()
            
            if op == '+': 
                values.append(a + b)
            elif op == '-': 
                values.append(a - b)
            elif op == '*': 
                values.append(a * b)
            elif op == '/': 
                if b == 0:
                    raise ZeroDivisionError()
                values.append(a / b)

        for token in processed_tokens:
            if token.replace('.', '', 1).isdigit():
                values.append(float(token))
            elif token == '(':
                ops.append(token)
            elif token == ')':
                while ops and ops[-1] != '(':
                    apply_op()
                if not ops or ops[-1] != '(':
                    raise ValueError()
                ops.pop()  
            elif token in precedence:
                while (ops and ops[-1] != '(' and 
                       precedence.get(ops[-1], 0) >= precedence[token]):
                    apply_op()
                ops.append(token)

        while ops:
            if ops[-1] in '()':
                raise ValueError()
            apply_op()

        if not values:
            raise ValueError()

        return values[0]

    def append_character(self, char: str) -> str:
        operators = "+-*/%"

        if self._should_reset and char.isdigit():
            self._expression = char
            self._should_reset = False
            return self._expression

        self._should_reset = False

        if self._expression == "0" and char not in operators and char != ".":
            self._expression = char
            return self._expression

        if char in operators and self._expression and self._expression[-1] in operators:
            self._expression = self._expression[:-1] + char
            return self._expression

        self._expression += char
        return self._expression

    def clear(self) -> str:
        self._expression = "0"
        self._should_reset = False
        return self._expression

    def backspace(self) -> str:
        if self._should_reset or self._expression == "Error":
            return self.clear()

        self._expression = self._expression[:-1]
        if not self._expression:
            self._expression = "0"

        return self._expression

    def square_root(self) -> str:
        return self._apply_unary_operation(lambda x: math.sqrt(x) if x >= 0 else None)

    def square(self) -> str:
        return self._apply_unary_operation(lambda x: x ** 2)

    def reciprocal(self) -> str:
        return self._apply_unary_operation(lambda x: 1 / x if x != 0 else None)

    def toggle_sign(self) -> str:
        return self._apply_unary_operation(lambda x: -x)

    def calculate(self) -> str:
        if not self._expression or self._expression == "Error":
            return "0"

        try:
            formatted_expr = self._expression.replace("%", "/100")
            val = self.evaluate_simple(formatted_expr)

            self._expression = self._format_result(val)
            self._should_reset = True
            return self._expression

        except (ZeroDivisionError, ValueError, TypeError, IndexError):
            self._expression = "0"
            self._should_reset = True
            return "Error"

    def _apply_unary_operation(self, func) -> str:
        try:
            val = float(self.evaluate_simple(self._expression))
            res = func(val)

            if res is None:
                raise ValueError("Math domain error")

            self._expression = self._format_result(res)
            self._should_reset = True
            return self._expression

        except Exception:
            self._expression = "0"
            self._should_reset = True
            return "Error"

    @staticmethod
    def _format_result(value: Union[int, float]) -> str:
        if isinstance(value, float):
            value = round(value, 10)
            if value.is_integer():
                return str(int(value))

        return str(value)