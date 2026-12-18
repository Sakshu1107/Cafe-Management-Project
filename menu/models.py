from django.db import models

# Create your models here.
from django.db import models


class MenuItem(models.Model):

    item_name = models.CharField(max_length=100)

    price = models.DecimalField(max_digits=8, decimal_places=2)

    food_type = models.CharField(
        max_length=10,
        choices=[
            ('Veg', 'Veg'),
            ('Non-Veg', 'Non-Veg'),
        ]
    )

    description = models.TextField()

    def __str__(self):
        return self.item_name

    
class Order(models.Model):

    customer_name = models.CharField(max_length=100)

    mobile_number = models.CharField(max_length=15)

    food_item = models.ForeignKey(
        MenuItem,
        on_delete=models.PROTECT
    )

    quantity = models.PositiveIntegerField(default=1)

    total_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.customer_name
