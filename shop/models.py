from django.db import models
import uuid  # Ye Tracking ID banane ke liye zaroori hai

# 1. Product Model (Ayurvedic Samaan)
class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    image = models.ImageField(upload_to='products/')

    def __str__(self):
        return self.name

# 2. Order Model (Customer aur Tracking ke liye)
class Order(models.Model):
    STATUS_CHOICES = (
        ('Pending', 'Pending - Order Mil Gaya'),
        ('Packed', 'Packed - Pack Ho Gaya'),
        ('Shipped', 'Shipped - Nikal Gaya'),
        ('Delivered', 'Delivered - Pahunch Gaya'),
    )

    # Unique Tracking ID (Isse log track karenge)
    tracking_id = models.CharField(max_length=12, unique=True, editable=False)
    
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    address = models.TextField()
    city = models.CharField(max_length=100, default="Lucknow")
    pincode = models.CharField(max_length=10)
    
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.tracking_id:
            # Ye automatic 'AYUR-XXXX' jaisa code banayega
            self.tracking_id = "AYUR-" + str(uuid.uuid4().hex[:6].upper())
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Order {self.tracking_id} - {self.first_name}"

# 3. Order Item (Ek order mein kitne samaan hain)
class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.quantity} x {self.product.name}"