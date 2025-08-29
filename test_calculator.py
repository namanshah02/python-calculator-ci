import unittest
from calculator import SimpleCalculator

class TestSimpleCalculator(unittest.TestCase):
    """Test cases for SimpleCalculator class"""
    
    def setUp(self):
        """Set up test fixtures before each test method"""
        self.calc = SimpleCalculator()
    
    def test_add_positive_numbers(self):
        """Test addition with positive numbers"""
        self.assertEqual(self.calc.add(10, 5), 15)
        self.assertEqual(self.calc.add(0, 0), 0)
    
    def test_add_negative_numbers(self):
        """Test addition with negative numbers"""
        self.assertEqual(self.calc.add(-5, -3), -8)
        self.assertEqual(self.calc.add(-5, 3), -2)
    
    def test_subtract(self):
        """Test subtraction operation"""
        self.assertEqual(self.calc.subtract(10, 5), 5)
        self.assertEqual(self.calc.subtract(0, 5), -5)
        self.assertEqual(self.calc.subtract(-5, -3), -2)
    
    def test_multiply(self):
        """Test multiplication operation"""
        self.assertEqual(self.calc.multiply(3, 4), 12)
        self.assertEqual(self.calc.multiply(-2, 3), -6)
        self.assertEqual(self.calc.multiply(0, 100), 0)
    
    def test_divide_normal(self):
        """Test division with normal cases"""
        self.assertEqual(self.calc.divide(10, 2), 5)
        self.assertEqual(self.calc.divide(9, 3), 3)
        self.assertAlmostEqual(self.calc.divide(10, 3), 3.333, places=3)
    
    def test_divide_by_zero(self):
        """Test division by zero handling"""
        result = self.calc.divide(10, 0)
        self.assertEqual(result, "Error: Cannot divide by zero!")
    
    def test_power(self):
        """Test power operation"""
        self.assertEqual(self.calc.power(2, 3), 8)
        self.assertEqual(self.calc.power(5, 2), 25)
        self.assertEqual(self.calc.power(10, 0), 1)

if __name__ == "__main__":
    print("Running Calculator Tests...")
    print("Author: Naman Shah (namanshah02)")
    print("=" * 40)
    unittest.main(verbosity=2)