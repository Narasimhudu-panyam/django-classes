from decimal import Decimal

from django.db import models

# Create your models here.

class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)
    
    class Meta:
        ordering = ["name"] 

    def __str__(self):
        return self.name
class Category(models.Model):
    name = models.CharField(max_length=50 , unique=True)
    position = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ["position", "name"]

    def __str__(self):
        return self.name


class Dish(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    veg = models.BooleanField(default=True)
    tags= models.ManyToManyField(Tag, blank=True, related_name="dishes")
    about = models.TextField(blank=True)
    is_available = models.BooleanField(default=True)
    photo = models.ImageField(upload_to="dishes/", blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="dishes",null =True, blank=True)
    


    class Meta:
            verbose_name = "Dish"
            verbose_name_plural = "Dishes"

    def __str__(self):
        return self.name
    


class Order(models.Model):
    customer_name= models.CharField(max_length=50)
    dish= models.ForeignKey(Dish , on_delete=models.PROTECT, null=True, blank=True)
    quantity = models.PositiveIntegerField(null=True, blank=True)
    parcel = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def total(self):
        if self.dish_id:
            return (self.quantity or 0) * self.dish.price
        return sum((item.line_total() for item in self.items.all()), start=Decimal("0.00"))
    
    def __str__(self):
        if self.dish_id:
            return f"Order by {self.customer_name} for {self.quantity} x {self.dish.name}"
        return f"Order {self.id} by {self.customer_name} (cart)"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    dish = models.ForeignKey(Dish, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=6, decimal_places=2)

    def line_total(self):
        return self.quantity * self.price

    def __str__(self):
        return f"{self.quantity} x {self.dish.name}"
