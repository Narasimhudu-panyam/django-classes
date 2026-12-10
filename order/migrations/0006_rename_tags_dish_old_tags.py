from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('order', '0005_category_dish_category'),
    ]

    operations = [
        migrations.RenameField(
            model_name='dish',
            old_name='tags',
            new_name='old_tags',
        ),
    ]