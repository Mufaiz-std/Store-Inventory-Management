from django.contrib import admin
from .models import Products
# Register your models here.
class ProductsAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'quantity', 'date_added']
    search_fields = ['name', 'description', 'category']
    list_filter=['date_added']
admin.site.register(Products, ProductsAdmin)