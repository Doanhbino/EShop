# Category/views.py
from django.shortcuts import render
from .models import Category

def list_categories(request):
    return render(request, 'Category/list.html', {'categories': Category.objects.all()})
