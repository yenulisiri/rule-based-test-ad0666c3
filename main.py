class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def __init__(self) -> None:
        self.result = 0.0
        print("Calculator initialized. Current result: 0.0")
    def add(self, a: float, b: float) -> float:
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            print("Error: Invalid input. Both arguments must be numbers.")
            return float('nan') # Not a Number to indicate error
        self.result = float(a) + float(b)
        print(f"Performed addition: {a} + {b} = {self.result}")
        return self.result
    def subtract(self, a: float, b: float) -> float:
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            print("Error: Invalid input. Both arguments must be numbers.")
            return float('nan')
        self.result = float(a) - float(b)
        print(f"Performed subtraction: {a} - {b} = {self.result}")
        return self.result
    def multiply(self, a: float, b: float) -> float:
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            print("Error: Invalid input. Both arguments must be numbers.")
            return float('nan')
        self.result = float(a) * float(b)
        print(f"Performed multiplication: {a} * {b} = {self.result}")
        return self.result
    def divide(self, a: float, b: float) -> float:
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            print("Error: Invalid input. Both arguments must be numbers.")
            return float('nan')
        if float(b) == 0:
            print("Error: Division by zero is not allowed.")
            return float('nan')
        self.result = float(a) / float(b)
        print(f"Performed division: {a} / {b} = {self.result}")
        return self.result
    def getResult(self) -> float:
        print(f"Current calculator result requested: {self.result}")
        return self.result
    def clear(self) -> None:
        self.result = 0.0
        print("Calculator state cleared. Result reset to 0.0")

class CalculatorUI:
    def __init__(self, calculator: Calculator=None, calculator : uses=None):
        self.calculator = calculator
        self.calculator : uses = calculator : uses
    def __init__(self) -> None:
        self.calculator = Calculator() # Assumes Calculator class is accessible
        print("CalculatorUI initialized.")
    def start(self) -> None:
        print("\\n--- Welcome to the Simple Calculator! ---")
        while True:
            self.showMenu()
            choice = input("Enter your choice (1-6): ").strip()
            if choice == '6':
                print("Exiting calculator. Goodbye!")
                break
            elif choice in ('1', '2', '3', '4', '5'):
                self.performCalculation(choice)
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")
            print("\\n----------------------------------------\\n")
    def showMenu(self) -> None:
        print("Available Operations:")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Clear Result")
        print("6. Exit")
    def getNumberInput(self, prompt: str) -> float:
        while True:
            try:
                value = float(input(prompt).strip())
                return value
            except ValueError:
                print("Invalid input. Please enter a valid number.")
    def performCalculation(self, choice: str) -> None:
        num1 = None
        num2 = None
        if choice != '5': # Operations requiring numbers
            num1 = self.getNumberInput("Enter first number: ")
            if choice in ('1', '2', '3', '4'): # Binary operations
                num2 = self.getNumberInput("Enter second number: ")
        result = float('nan') # Initialize with NaN to indicate no valid result yet
        if choice == '1':
            result = self.calculator.add(num1, num2)
        elif choice == '2':
            result = self.calculator.subtract(num1, num2)
        elif choice == '3':
            result = self.calculator.multiply(num1, num2)
        elif choice == '4':
            result = self.calculator.divide(num1, num2)
        elif choice == '5':
            self.calculator.clear()
            print(f"Current result after clear: {self.calculator.getResult()}")
            return # No result to display for clear operation
        if not isinstance(result, (int, float)) or result == float('nan'):
            print("Operation failed due to invalid input or error.")
        else:
            print(f"Operation successful. Current result: {self.calculator.getResult()}")

if __name__ == "__main__":
    calculator = Calculator()
    try:
        calculator_ui = CalculatorUI(calculator)
    except TypeError:
        calculator_ui = CalculatorUI()
    if hasattr(calculator_ui, 'calculator') and getattr(calculator_ui, 'calculator', None) is None:
        setattr(calculator_ui, 'calculator', calculator)
    if hasattr(calculator_ui, 'start') and callable(getattr(calculator_ui, 'start')):
        calculator_ui.start()

