# Category/admin.py
from django.contrib import admin
from .models import Category

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'Name', 'Code', 'Parent')
    search_fields = ('Name', 'Code')

# Product/admin.py
from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'Title', 'ProductCode', 'Price', 'category')
    search_fields = ('Title', 'ProductCode')
    list_filter = ('category',)
