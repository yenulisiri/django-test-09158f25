from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculator

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator = Calculator.objects.create()

    def test_model_creation(self):
        calculator = Calculator.objects.create()
        self.assertIsInstance(calculator, Calculator)
        self.assertEqual(calculator.result, 0.0)

    def test_model_validation(self):
        pass

    def test_model_methods(self):
        self.assertEqual(self.calculator.add(5.5, 3.2), 8.7)
        self.assertEqual(self.calculator.result, 8.7)
        self.assertEqual(self.calculator.add(123456789.12345, 0.0), 123456789.12345)
        self.assertEqual(self.calculator.result, 123456789.12345)

        with self.assertRaises(ValidationError) as context:
            self.calculator.add("invalid", 3.2)
        self.assertEqual(str(context.exception), "['Inputs must be floating-point numbers.']")

        self.calculator.result = 10.0 # Reset to ensure subtraction is tested against a baseline
        self.assertEqual(self.calculator.subtract(10.5, 3.2), 7.3)
        self.assertEqual(self.calculator.result, 7.3)
        self.calculator.result = 10.0
        self.assertEqual(self.calculator.subtract(5.0, 5.0), 0.0)
        self.assertEqual(self.calculator.result, 0.0)
        self.calculator.result = 10.0
        self.assertEqual(self.calculator.subtract(2.5, 7.5), -5.0)
        self.assertEqual(self.calculator.result, -5.0)

        with self.assertRaises(ValidationError) as context:
            self.calculator.subtract("invalid", 3.2)
        self.assertEqual(str(context.exception), "['Inputs must be floating-point numbers.']")

        self.calculator.result = 10.0
        self.assertEqual(self.calculator.multiply(2.5, 4.0), 10.0)
        self.assertEqual(self.calculator.result, 10.0)
        self.calculator.result = 10.0
        self.assertEqual(self.calculator.multiply(-3.5, 2.0), -7.0)
        self.assertEqual(self.calculator.result, -7.0)
        self.calculator.result = 10.0
        self.assertEqual(self.calculator.multiply(5.1, 0.0), 0.0)
        self.assertEqual(self.calculator.result, 0.0)

        with self.assertRaises(ValidationError) as context:
            self.calculator.multiply("invalid", 3.2)
        self.assertEqual(str(context.exception), "['Inputs must be floating-point numbers.']")

        self.calculator.result = 10.0
        self.assertEqual(self.calculator.divide(10.0, 2.0), 5.0)
        self.assertEqual(self.calculator.result, 5.0)
        self.calculator.result = 10.0
        self.assertEqual(self.calculator.divide(0.0, 5.0), 0.0)
        self.assertEqual(self.calculator.result, 0.0)

        with self.assertRaises(ValidationError) as context:
            self.calculator.divide("invalid", 3.2)
        self.assertEqual(str(context.exception), "['Inputs must be floating-point numbers.']")

        with self.assertRaises(ValidationError) as context:
            self.calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "['Cannot divide by zero.']")

        self.calculator.result = 10.0
        self.calculator.clear()
        self.assertEqual(self.calculator.result, 0.0)

        self.assertEqual(str(self.calculator), "Calculator (Result: 0.0)")
        self.calculator.add(1.0, 2.0)
        self.assertEqual(str(self.calculator), "Calculator (Result: 3.0)")