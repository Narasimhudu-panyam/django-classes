from django.contrib import admin

from .models import Dish, Order


@admin.register(Dish)
class DishAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "veg", "is_available")
    list_filter = ("veg", "is_available")
    search_fields = ("name", "tags", "about")


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "customer_name", "dish", "quantity", "parcel", "created_at")
    list_filter = ("parcel", "created_at")
    search_fields = ("customer_name", "dish__name")
    date_hierarchy = "created_at"
