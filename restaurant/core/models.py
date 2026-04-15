from django.db import models

CATEGORY_CHOICES = [
    ('starters', 'Starters'),
    ('main', 'Main Course'),
    ('desserts', 'Desserts'),
    ('drinks', 'Drinks'),
]

ORDER_TYPE_CHOICES = [
    ('delivery', 'Delivery'),
    ('dine_in', 'Dine-In'),
]

STATUS_CHOICES = [
    ('received', 'Received'),
    ('preparing', 'Preparing'),
    ('transit', 'On the Way / Ready to Serve'),
    ('completed', 'Completed'),
]

class Menu(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    description = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='main')
    image = models.URLField(max_length=500, blank=True, default='')

    def __str__(self):
        return self.name

class Order(models.Model):
    customer_name = models.CharField(max_length=100, default='Guest')
    order_type = models.CharField(max_length=20, choices=ORDER_TYPE_CHOICES, default='delivery')
    phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    table_number = models.CharField(max_length=10, blank=True)
    items = models.TextField()
    total = models.IntegerField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='received')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} - ₹{self.total}"