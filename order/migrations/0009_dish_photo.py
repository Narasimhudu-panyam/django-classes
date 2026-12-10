from django.db import migrations, models


def attach_default_photos(apps, schema_editor):
    Dish = apps.get_model("order", "Dish")
    photos = {
        "Masala Dosa": "dishes/masala_dosa.webp",
        "Idli Vada": "dishes/idli_vada.webp",
    }
    for dish in Dish.objects.filter(name__in=photos):
        if not dish.photo:
            dish.photo = photos[dish.name]
            dish.save(update_fields=["photo"])


class Migration(migrations.Migration):

    dependencies = [
        ("order", "0008_remove_dish_old_tags"),
    ]

    operations = [
        migrations.AddField(
            model_name="dish",
            name="photo",
            field=models.ImageField(blank=True, null=True, upload_to="dishes/"),
        ),
        migrations.RunPython(attach_default_photos, migrations.RunPython.noop),
    ]
