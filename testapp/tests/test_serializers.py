from django.test import TestCase
from rest_framework.exceptions import ValidationError
from testapp.models import Calculator
from testapp.serializers import CalculatorSerializer, CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.calculator = Calculator.objects.create()

    def test_calculator_serializer_valid_data(self):
        data = {'result': 10.0}  # Result is read_only so won't be used on creation
        serializer = CalculatorSerializer(instance=self.calculator)
        self.assertEqual(serializer.data['result'], 0.0) # Should still serialize existing result

    def test_calculation_serializer_valid_data(self):
        data = {'a': 5.0, 'b': 3.2, 'operation': 'add'}
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        self.assertEqual(serializer.validated_data['a'], 5.0)
        self.assertEqual(serializer.validated_data['b'], 3.2)
        self.assertEqual(serializer.validated_data['operation'], 'add')


    def test_calculation_serializer_invalid_data(self):
        data = {'b': 3.2, 'operation': 'add'}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('a', serializer.errors)

        data = {'a': 5.0, 'b': 3.2, 'operation': 'invalid'}
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid()) # Still considered valid as there is no validation on the operation field itself in the serializer

        data = {'a': 'abc', 'b': 3.2, 'operation': 'add'}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('a', serializer.errors)