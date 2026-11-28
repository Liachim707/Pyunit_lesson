from typing import Union
import math
from app.error import InvalidInputException

numeric = Union[int, float]


class Calculator:

    @staticmethod
    def sum(*args):
        for arg in args:
            if not isinstance(arg, numeric):
                raise TypeError
        return sum(args)

    @staticmethod
    def subtract(a: numeric, b: numeric) -> numeric:
        return a - b

    @staticmethod
    def multiply(a: numeric, b: numeric) -> numeric:
        return a * b

    @staticmethod
    def divide(a: numeric, b: numeric) -> numeric:
        return a / b

    def log(self, a: numeric, base: numeric) -> numeric:
        # bool является подклассом int, но не должен приниматься как число
        if (
            isinstance(a, bool)
            or isinstance(base, bool)
            or not (isinstance(a, numeric) and isinstance(base, numeric))
        ):
            raise TypeError

        if a > 0 and a != 1 and base > 0 and base != 1:
            return math.log(a, base)
        else:
            raise InvalidInputException(self.log, a, base)


if __name__ == "__main__":
    calc = Calculator()
    print(calc.log(8, 2))
