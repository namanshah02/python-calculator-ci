import sys

class SimpleCalculator:
    """A simple calculator for basic mathematical operations"""
    
    def add(self, num1, num2):
        """Add two numbers"""
        return num1 + num2
    
    def subtract(self, num1, num2):
        """Subtract second number from first"""
        return num1 - num2
    
    def multiply(self, num1, num2):
        """Multiply two numbers"""
        return num1 * num2
    
    def divide(self, num1, num2):
        """Divide first number by second"""
        if num2 == 0:
            return "Error: Cannot divide by zero!"
        return num1 / num2
    
    def power(self, num1, num2):
        """Calculate num1 to the power of num2"""
        return num1 ** num2

def main():
    """Main function to demonstrate calculator"""
    calc = SimpleCalculator()
    
    print("=== Python Calculator Demo ===")
    print("Author: Naman Shah (namanshah02)")
    print("Email: naman.n.shah01@gmail.com")
    print("=" * 35)
    
    # Demo calculations
    print(f"Addition: 15 + 7 = {calc.add(15, 7)}")
    print(f"Subtraction: 15 - 7 = {calc.subtract(15, 7)}")
    print(f"Multiplication: 15 * 7 = {calc.multiply(15, 7)}")
    print(f"Division: 15 / 7 = {calc.divide(15, 7):.2f}")
    print(f"Power: 2 ^ 8 = {calc.power(2, 8)}")
    print(f"Division by zero: 15 / 0 = {calc.divide(15, 0)}")
    
    # Interactive mode
    if len(sys.argv) > 1 and sys.argv[1] == "interactive":
        print("\n--- Interactive Mode ---")
        try:
            num1 = float(input("Enter first number: "))
            operation = input("Enter operation (+, -, *, /, ^): ")
            num2 = float(input("Enter second number: "))
            
            if operation == "+":
                result = calc.add(num1, num2)
            elif operation == "-":
                result = calc.subtract(num1, num2)
            elif operation == "*":
                result = calc.multiply(num1, num2)
            elif operation == "/":
                result = calc.divide(num1, num2)
            elif operation == "^":
                result = calc.power(num1, num2)
            else:
                result = "Invalid operation"
            
            print(f"Result: {num1} {operation} {num2} = {result}")
        except ValueError:
            print("Error: Please enter valid numbers")
        except KeyboardInterrupt:
            print("\nCalculator closed by user")

if __name__ == "__main__":
    main()