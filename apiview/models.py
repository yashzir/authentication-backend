from django.db import models
from django.contrib.auth.models import User, AbstractUser


class CustomUSer(AbstractUser):
    phone = models.CharField(max_length=15, blank=True, null=True)

    
# clas
# Create your models here.
class NewProducts(models.Model):
    name = models.CharField(max_length=100, blank=True, null=True)
    img_url = models.TextField(blank=True, null=True) #200
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name    