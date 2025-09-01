from django.contrib import admin
from .models import Car, Color, Brand

# Register your models here.
admin.site.register(Brand)
admin.site.register(Color)

class CarsAdmin(admin.ModelAdmin):
    list_display = ('brand', 'name', 'year', 'description', 'image', 'price', 'color')
    list_display_links = ('name',)
    list_editable = ('brand', 'year')
    list_filter = ('brand','year')
admin.site.register(Car, CarsAdmin)
