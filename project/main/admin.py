from django.contrib import admin
from .models import Car, Color, Brand

# Register your models here.
admin.site.register(Brand)
admin.site.register(Color)
admin.site.register(Car)
