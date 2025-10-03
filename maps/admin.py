from django.contrib import admin
from .models import TargetLocation, SalesLocation

@admin.register(TargetLocation)
class TargetLocationAdmin(admin.ModelAdmin):
    list_display = ('name', 'latitude', 'longitude', 'created_by')

@admin.register(SalesLocation)
class SalesLocationAdmin(admin.ModelAdmin):
    list_display = ('sales', 'latitude', 'longitude', 'timestamp')
