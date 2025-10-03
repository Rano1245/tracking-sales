from django.db import models
from django.contrib.auth.models import User

# Titik tujuan yang dibuat manajemen
class TargetLocation(models.Model):
    name = models.CharField(max_length=100)
    latitude = models.FloatField()
    longitude = models.FloatField()
    description = models.TextField(blank=True, null=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

# Lokasi real-time dari sales
class SalesLocation(models.Model):
    sales = models.ForeignKey(User, on_delete=models.CASCADE)
    latitude = models.FloatField()
    longitude = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sales.username} - {self.timestamp}"
