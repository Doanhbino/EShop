from django.shortcuts import render
from Category.models import Category
from Product.models import Product
# Create your views here.
def Index(request):
    data = {}
    categories =  Category.objects.all()
    product = Product.objects.all()[:13]
    data['categories'] = categories
    data['product'] = product
    return render(request, 'Home/index.html', data)
