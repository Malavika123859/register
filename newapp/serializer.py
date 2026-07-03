from rest_framework import serializers
from .models import Employee



class Employeeserializer(serializers.ModelSerializer):
    name=serializers.CharField(max_length=100)
    age=serializers.IntegerField()
    salary=serializers.FloatField()
    class Meta:
        model=Employee
        fields=('__all__')