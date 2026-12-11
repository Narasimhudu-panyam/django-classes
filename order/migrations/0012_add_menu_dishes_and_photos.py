from django.db import migrations


def add_menu_dishes_and_photos(apps, schema_editor):
    Dish = apps.get_model("order", "Dish")

    photos = {
        "Filter Coffee": "dishes/coffee.jpg",
        "Pongal": "dishes/pongal.jpg",
        "Chicken Biryani": "dishes/chicken biryani .jpg",
    }
    for name, photo in photos.items():
        Dish.objects.filter(name=name).update(photo=photo)

    Dish.objects.update_or_create(
        name="Chicken 65",
        defaults={
            "price": "120.00",
            "veg": False,
            "about": "Crispy, spicy fried chicken tossed with aromatic spices.",
            "is_available": True,
            "photo": "dishes/chicken 65.jpg",
        },
    )
    Dish.objects.update_or_create(
        name="Tea",
        defaults={
            "price": "15.00",
            "veg": True,
            "about": "Freshly brewed tea with milk and warming spices.",
            "is_available": True,
            "photo": "dishes/tea.webp",
        },
    )


class Migration(migrations.Migration):
    dependencies = [
        ("order", "0011_alter_order_dish_alter_order_quantity_orderitem"),
    ]

    operations = [
        migrations.RunPython(add_menu_dishes_and_photos, migrations.RunPython.noop),
    ]
