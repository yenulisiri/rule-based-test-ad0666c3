import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
import math
from main import Calculator, CalculatorUI


class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_numbers(self):
        result = self.calculator.add(5.5, 3.2)
        self.assertEqual(result, 8.7)
        self.assertEqual(self.calculator.result, 8.7)

    def test_add_negative_numbers(self):
        result = self.calculator.add(-2.0, -3.5)
        self.assertEqual(result, -5.5)
        self.assertEqual(self.calculator.result, -5.5)

    def test_add_mixed_numbers(self):
        result = self.calculator.add(-5, 10)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.result, 5.0)

    def test_add_zero(self):
        result = self.calculator.add(0, 7.2)
        self.assertEqual(result, 7.2)
        self.assertEqual(self.calculator.result, 7.2)

    def test_add_invalid_input(self):
        result = self.calculator.add("hello", 5)
        self.assertTrue(math.isnan(result))
        self.assertEqual(self.calculator.result, 7.2) #result should stay the same as last test

    def test_subtract_positive_numbers(self):
        result = self.calculator.subtract(10.0, 3.5)
        self.assertEqual(result, 6.5)
        self.assertEqual(self.calculator.result, 6.5)

    def test_subtract_negative_numbers(self):
        result = self.calculator.subtract(-5.0, -2.0)
        self.assertEqual(result, -3.0)
        self.assertEqual(self.calculator.result, -3.0)

    def test_subtract_mixed_numbers(self):
        result = self.calculator.subtract(5, -3)
        self.assertEqual(result, 8.0)
        self.assertEqual(self.calculator.result, 8.0)

    def test_subtract_zero(self):
        result = self.calculator.subtract(8, 0)
        self.assertEqual(result, 8.0)
        self.assertEqual(self.calculator.result, 8.0)

    def test_subtract_invalid_input(self):
        result = self.calculator.subtract(5, "world")
        self.assertTrue(math.isnan(result))
        self.assertEqual(self.calculator.result, 8.0) #result should stay the same as last test

    def test_multiply_positive_numbers(self):
        result = self.calculator.multiply(2.5, 4)
        self.assertEqual(result, 10.0)
        self.assertEqual(self.calculator.result, 10.0)

    def test_multiply_negative_numbers(self):
        result = self.calculator.multiply(-2, 5.0)
        self.assertEqual(result, -10.0)
        self.assertEqual(self.calculator.result, -10.0)

    def test_multiply_mixed_numbers(self):
        result = self.calculator.multiply(-3.0, -4.0)
        self.assertEqual(result, 12.0)
        self.assertEqual(self.calculator.result, 12.0)

    def test_multiply_zero(self):
        result = self.calculator.multiply(10, 0)
        self.assertEqual(result, 0.0)
        self.assertEqual(self.calculator.result, 0.0)

    def test_multiply_invalid_input(self):
        result = self.calculator.multiply(2, [1, 2])
        self.assertTrue(math.isnan(result))
        self.assertEqual(self.calculator.result, 0.0)

    def test_divide_positive_numbers(self):
        result = self.calculator.divide(10, 2)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.result, 5.0)

    def test_divide_negative_numbers(self):
        result = self.calculator.divide(-10.0, 2.5)
        self.assertEqual(result, -4.0)
        self.assertEqual(self.calculator.result, -4.0)

    def test_divide_mixed_numbers(self):
        result = self.calculator.divide(5, -2)
        self.assertEqual(result, -2.5)
        self.assertEqual(self.calculator.result, -2.5)

    def test_divide_zero_numerator(self):
        result = self.calculator.divide(0, 5)
        self.assertEqual(result, 0.0)
        self.assertEqual(self.calculator.result, 0.0)

    def test_divide_by_zero(self):
        result = self.calculator.divide(10, 0)
        self.assertTrue(math.isnan(result))
        self.assertEqual(self.calculator.result, 0.0) #Value should remain unchanged

    def test_divide_invalid_input(self):
        result = self.calculator.divide(10, None)
        self.assertTrue(math.isnan(result))
        self.assertEqual(self.calculator.result, 0.0)

    def test_get_result(self):
        self.calculator.add(5, 3)
        result = self.calculator.getResult()
        self.assertEqual(result, 8.0)

    def test_clear(self):
        self.calculator.add(5, 3)
        self.calculator.clear()
        result = self.calculator.getResult()
        self.assertEqual(result, 0.0)

class TestCalculatorUI(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()
        self.calculator_ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['1', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_ui_add_operation(self, stdout_mock, input_mock):
        self.calculator_ui.start()
        self.assertIn("Performed addition: 10.0 + 5.0 = 15.0", stdout_mock.getvalue())
        self.assertIn("Current result: 15.0", stdout_mock.getvalue())
        self.assertIn("Exiting calculator. Goodbye!", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['2', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_ui_subtract_operation(self, stdout_mock, input_mock):
        self.calculator_ui.start()
        self.assertIn("Performed subtraction: 10.0 - 5.0 = 5.0", stdout_mock.getvalue())
        self.assertIn("Current result: 5.0", stdout_mock.getvalue())
        self.assertIn("Exiting calculator. Goodbye!", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['3', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_ui_multiply_operation(self, stdout_mock, input_mock):
        self.calculator_ui.start()
        self.assertIn("Performed multiplication: 10.0 * 5.0 = 50.0", stdout_mock.getvalue())
        self.assertIn("Current result: 50.0", stdout_mock.getvalue())
        self.assertIn("Exiting calculator. Goodbye!", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['4', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_ui_divide_operation(self, stdout_mock, input_mock):
        self.calculator_ui.start()
        self.assertIn("Performed division: 10.0 / 5.0 = 2.0", stdout_mock.getvalue())
        self.assertIn("Current result: 2.0", stdout_mock.getvalue())
        self.assertIn("Exiting calculator. Goodbye!", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_ui_clear_operation(self, stdout_mock, input_mock):
        self.calculator_ui.start()
        self.assertIn("Calculator state cleared. Result reset to 0.0", stdout_mock.getvalue())
        self.assertIn("Current result after clear: 0.0", stdout_mock.getvalue())
        self.assertIn("Exiting calculator. Goodbye!", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_ui_exit_operation(self, stdout_mock, input_mock):
        self.calculator_ui.start()
        self.assertIn("Exiting calculator. Goodbye!", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_ui_invalid_choice(self, stdout_mock, input_mock):
        self.calculator_ui.start()
        self.assertIn("Invalid choice. Please enter a number between 1 and 6.", stdout_mock.getvalue())
        self.assertIn("Exiting calculator. Goodbye!", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['1', 'abc', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_ui_invalid_number_input(self, stdout_mock, input_mock):
        self.calculator_ui.start()
        self.assertIn("Invalid input. Please enter a valid number.", stdout_mock.getvalue())
        self.assertIn("Performed addition: nan + 5.0 = nan", stdout_mock.getvalue())
        self.assertIn("Operation failed due to invalid input or error.", stdout_mock.getvalue())
        self.assertIn("Exiting calculator. Goodbye!", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_ui_division_by_zero(self, stdout_mock, input_mock):
        self.calculator_ui.start()
        self.assertIn("Error: Division by zero is not allowed.", stdout_mock.getvalue())
        self.assertIn("Performed division: 10.0 / 0.0 = nan", stdout_mock.getvalue())
        self.assertIn("Operation failed due to invalid input or error.", stdout_mock.getvalue())
        self.assertIn("Exiting calculator. Goodbye!", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['1', '5', '3', '2', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_multiple_operations(self, stdout_mock, input_mock):
        self.calculator_ui.start()
        self.assertIn("Performed addition: 5.0 + 3.0 = 8.0", stdout_mock.getvalue())
        self.assertIn("Current result: 8.0", stdout_mock.getvalue())
        self.assertIn("Exiting calculator. Goodbye!", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['1', '1', '2', '3', '4', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_ui_nan_operation(self, stdout_mock, input_mock):
        self.calculator_ui.start()
        self.assertIn("Invalid input. Please enter a valid number.", stdout_mock.getvalue())
        self.assertIn("Performed addition: 1.0 + 2.0 = 3.0", stdout_mock.getvalue())
        self.assertIn("Current result: 3.0", stdout_mock.getvalue())
        self.assertIn("Exiting calculator. Goodbye!", stdout_mock.getvalue())