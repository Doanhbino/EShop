# Category/urls.py
from django.urls import path
from . import views
app_name = 'category'
urlpatterns = [
    path('', views.list_categories, name='list'),
]
