import unittest 
from calculator import add, subtract, multiply, divide, power ,modulo

from calculator import add, subtract, multiply, divide, power ,  average 

from calculator import add, subtract, multiply, divide, power ,percent
from calculator import add, subtract, multiply, divide, power ,maximum

 
class TestCalculator(unittest.TestCase): 
    def test_add(self): 
        self.assertEqual(add(2, 3), 5) 
 
    def test_subtract(self): 
        self.assertEqual(subtract(5, 3), 2) 
 
    def test_multiply(self): 
        self.assertEqual(multiply(4, 3), 12) 
 
    def test_divide(self): 
        self.assertEqual(divide(6, 3), 2) 
        with self.assertRaises(ValueError): 
            divide(1, 0) 
 
    def test_power(self): 
        self.assertEqual(power(2, 3), 8) 

    def test_modulo(self):
        self.assertEqual(modulo(7, 3), 1) 

      
    def test_average(self): 
        self.assertEqual(average([2, 4, 6]), 4) 
    def test_percent(self): 
            self.assertEqual(percent(25, 200),12.5)
    def test_maximumr(self): 
            self.assertEqual(maximum([3, 9, 4]),9) 

if __name__ == "__main__": 
    unittest.main()
