from django.db import models

class Category(models.Model):
    Name = models.CharField(max_length=200)
    Code = models.CharField(max_length=50, unique=True)
    Parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.SET_NULL, related_name='children')
    Img = models.ImageField(upload_to='categories/', null=True, blank=True)

    def __str__(self):
        return self.Name
