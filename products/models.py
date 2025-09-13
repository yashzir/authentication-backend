from django.db import models

# Create your models here.
class Batch12To1Info(models.Model):
    name = models.CharField(max_length=100, blank=True, null=True)
    status = models.BooleanField(default=False)
    skills = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.skills

class Category(models.Model):
    name = models.CharField(max_length=100, blank=True, null=True)
    img_url = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

class ProductInfo(models.Model):
    name = models.CharField(max_length=100, blank=True, null=True)
    img_url = models.TextField(blank=True, null=True) #200
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    description = models.TextField(blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.name    

