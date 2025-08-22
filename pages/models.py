from django.db import models

class Flight(models.Model):
    id = models.IntegerField(max_length=10, primary_key=True)
    name = models.CharField(max_length=30)
    type = models.CharField(max_length=30)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    
# Create your models here.
