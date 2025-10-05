from django.urls import path
from . import views

app_name = "product"

urlpatterns = [
    path('<int:category_id>/', views.list_by_category, name='list_by_category'),
    path('detail/<int:product_id>/', views.detail, name='detail'),
]
