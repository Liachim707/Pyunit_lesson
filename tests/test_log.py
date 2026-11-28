import unittest
import math
from parameterized import parameterized

from app.main import Calculator
from app.error import InvalidInputException


class TestLog(unittest.TestCase):

    def setUp(self):
        # Фикстура: создаём калькулятор перед каждым тестом
        self.calc = Calculator()

    @parameterized.expand([
        ("integer_values", 8, 2, 3),
        ("decimal_values", 100, 10, 2),
        ("natural_log", math.e, math.e, 1),
        ("fractional_result", 2, 4, 0.5),
    ])
    def test_log_valid_values(self, name, a, base, expected):
        actual = self.calc.log(a, base)
        self.assertAlmostEqual(actual, expected, places=6)

    @parameterized.expand([
        ("string_first_argument", "abc", 2),
        ("string_base", 8, "2"),
        ("none_first_argument", None, 2),
        ("none_base", 8, None),
        ("list_argument", [], 2),
        ("boolean_first_argument", True, 2),
        ("boolean_base", 8, False),
    ])
    def test_log_invalid_types(self, name, a, base):
        with self.assertRaises(TypeError):
            self.calc.log(a, base)

    @parameterized.expand([
        ("zero_argument", 0, 2),
        ("negative_argument", -8, 2),
        ("one_argument", 1, 2),
        ("zero_base", 8, 0),
        ("negative_base", 8, -2),
        ("nan_argument", float("nan"), 2),
        ("nan_base", 8, float("nan")),
    ])
    def test_log_outside_domain(self, name, a, base):
        with self.assertRaises(InvalidInputException):
            self.calc.log(a, base)

    def test_log_base_one(self):
        # Дополнительный тест: основание логарифма не может быть равно 1
        with self.assertRaises(InvalidInputException):
            self.calc.log(8, 1)

    def test_log_exception_message(self):
        # Проверяем содержимое сообщения об ошибке
        with self.assertRaises(InvalidInputException) as context:
            self.calc.log(0, 2)

        self.assertIn("log's function domain", str(context.exception))


if __name__ == "__main__":
    unittest.main()
