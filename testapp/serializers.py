from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculator

class CalculatorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculator
        fields = ['id', 'result']
        read_only_fields = ['id', 'result']


class CalculationSerializer(serializers.Serializer):
    a = serializers.FloatField()
    b = serializers.FloatField()
    operation = serializers.CharField()