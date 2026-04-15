from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

# Create your models here.
class Category(models.Model):
   name = models.CharField(max_length=255)
    

   def __str__(self):
       return self.name
   class Meta:
       ordering = ('name',)
       verbose_name_plural = "Categories"

class Product(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.ForeignKey(Category, related_name='Product', on_delete=models.CASCADE)
    is_sold = models.BooleanField(default=False)
    image = models.ImageField(upload_to='Product_images', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, related_name='Product', on_delete=models.CASCADE)

    def __str__(self):
        return self.name