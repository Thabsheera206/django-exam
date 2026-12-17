from rest_framework import serializers
from django.contrib.auth.models import User
from .models import ServiceRequest

class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'email', 'password']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

class ServiceRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceRequest
        fields = '__all__'

        def validate_customer_name(self, value):
            if not value or not value.strip():
                raise serializers.ValidationError("Customer name should not be empty")
            return value

        def validate_vehicle_number(self,value):
            if not value or not value.strip():
                raise serializers.ValidationError("vehicle number should not be empty")

        def validate_description(self,value):
            if not value or not value.strip():
                raise serializers.ValidationError("description should not be empty")
            


            
    


