from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculator
from .serializers import CalculatorSerializer, CalculationSerializer
from rest_framework import permissions


class CalculatorAPIView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        """Returns the current calculator state (result)."""
        calculator, created = Calculator.objects.get_or_create(pk=1)  # Ensure only one calculator instance exists.
        serializer = CalculatorSerializer(calculator)
        return Response(serializer.data)

    def post(self, request):
        """Performs a calculation based on the provided data."""
        calculator, created = Calculator.objects.get_or_create(pk=1)
        serializer = CalculationSerializer(data=request.data)
        if serializer.is_valid():
            a = serializer.validated_data['a']
            b = serializer.validated_data['b']
            operation = serializer.validated_data['operation']

            try:
                if operation == 'add':
                    result = calculator.add(a, b)
                elif operation == 'subtract':
                    result = calculator.subtract(a, b)
                elif operation == 'multiply':
                    result = calculator.multiply(a, b)
                elif operation == 'divide':
                    result = calculator.divide(a, b)
                else:
                    return Response({"error": "Invalid operation"}, status=status.HTTP_400_BAD_REQUEST)

                calculator_serializer = CalculatorSerializer(calculator)
                return Response(calculator_serializer.data, status=status.HTTP_200_OK)

            except ValidationError as e:
                return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
            except Exception as e:
                 return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    def delete(self, request):
        """Resets the calculator state."""
        calculator, created = Calculator.objects.get_or_create(pk=1)
        calculator.clear()
        serializer = CalculatorSerializer(calculator)
        return Response(serializer.data, status=status.HTTP_200_OK)