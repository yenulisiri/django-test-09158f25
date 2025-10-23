from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

class Calculator(models.Model):
    result = models.FloatField(default=0.0)

    def add(self, a, b):
        """Adds two floating-point numbers and updates the result."""
        if not isinstance(a, float) or not isinstance(b, float):
            raise ValidationError("Inputs must be floating-point numbers.")
        self.result = a + b
        self.save()
        return self.result

    def subtract(self, a, b):
        """Subtracts two floating-point numbers and updates the result."""
        if not isinstance(a, float) or not isinstance(b, float):
            raise ValidationError("Inputs must be floating-point numbers.")
        self.result = a - b
        self.save()
        return self.result

    def multiply(self, a, b):
        """Multiplies two floating-point numbers and updates the result."""
        if not isinstance(a, float) or not isinstance(b, float):
            raise ValidationError("Inputs must be floating-point numbers.")
        self.result = a * b
        self.save()
        return self.result

    def divide(self, a, b):
        """Divides two floating-point numbers and updates the result."""
        if not isinstance(a, float) or not isinstance(b, float):
            raise ValidationError("Inputs must be floating-point numbers.")
        if b == 0:
            raise ValidationError("Cannot divide by zero.")
        self.result = a / b
        self.save()
        return self.result

    def clear(self):
        """Resets the calculator state."""
        self.result = 0.0
        self.save()

    def __str__(self):
        return f"Calculator (Result: {self.result})"