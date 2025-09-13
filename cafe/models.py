from django.db import models
from django.contrib.auth.models import User


class Customer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)  # link with built-in User
    phone = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    profile_pic = models.ImageField(upload_to='profile_pics/', blank=True, null=True)

    def __str__(self):
        return self.user.username

class Product(models.Model):
    CATEGORY_CHOICES = [
        ('burger', 'burger'),
        ('pizza', 'pizza'),
        ('sandwich', 'sandwich'),
        ('cold-drinks', 'Cold Drinks'),
    ]
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to="products/", null=True, blank=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='coffee')
    price = models.DecimalField(max_digits=6, decimal_places=2)
    description = models.TextField(default="No description available")
    liked=models.BooleanField(default=False,null=True, blank=True)

    def __str__(self):
        return self.name
