from django.db import models
from django.contrib.auth.models import User

class ServiceRequest(models.Model):
    customer_name = models.CharField(max_length=100)
    vehicle_number = models.CharField(max_length=100)
    vehicle_type = models.CharField(max_length=100)
    service_type = models.CharField(max_length=100)
    service_date = models.DateField()
    description = models.TextField()
    estimated_cost = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, default="pending")

    def __str__(self):
        return self.customer_name