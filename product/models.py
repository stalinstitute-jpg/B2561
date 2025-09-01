from django.db import models
from django.contrib.auth.models import User
from decimal import Decimal

# Product model
class Product(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField()
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

# Order model (only one product per order)
class Order(models.Model):
    PAYMENT_METHOD_CHOICES = [
        ('COD', 'Cash on Delivery'),
        ('CARD', 'Credit/Debit Card'),
        ('ONLINE', 'Online Transfer'),
    ]

    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(default=1)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    payment_method = models.CharField(max_length=10, choices=PAYMENT_METHOD_CHOICES)
    is_paid = models.BooleanField(default=False)
    order_date = models.DateTimeField(auto_now_add=True)
    shipping_address = models.CharField(max_length=255)

    def __str__(self):
        return f"Order #{self.pk} - {self.product.name}"

    def save(self, *args, **kwargs): 
        if self.product:
            self.total_price = self.product.price * self.quantity
        super().save(*args, **kwargs)
