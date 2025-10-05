from django.db import models
from Category.models import Category

class Product(models.Model):
    ProductCode = models.CharField(max_length=20, unique=True)
    Price = models.DecimalField(max_digits=10, decimal_places=2)  # 2 chữ số lẻ
    Title = models.CharField(max_length=500)
    Size = models.CharField(max_length=100, blank=True)  # sẽ thay bằng biến thể size/màu ở bước 3
    Description = models.TextField(blank=True)
    Img1 = models.ImageField(upload_to='products/', null=True, blank=True)  # chuyển sang ImageField
    Img2 = models.ImageField(upload_to='products/', null=True, blank=True)
    Img3 = models.ImageField(upload_to='products/', null=True, blank=True)
    Img4 = models.ImageField(upload_to='products/', null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')  # đổi tên field

    def __str__(self):
        return f"{self.Title} ({self.ProductCode})"
