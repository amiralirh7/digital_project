from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('products', '0001_initial'),
    ]

    operations = [
        migrations.RenameField(
            model_name='product',
            old_name='create_time',
            new_name='created_time',
        ),
        migrations.RenameField(
            model_name='category',
            old_name='update_time',
            new_name='updated_time',
        ),
        migrations.RenameField(
            model_name='product',
            old_name='update_time',
            new_name='updated_time',
        ),
        migrations.AlterField(
            model_name='product',
            name='created_time',
            field=models.DateTimeField(
                auto_now_add=True,
                verbose_name='created time',
            ),
        ),
        migrations.AlterField(
            model_name='category',
            name='updated_time',
            field=models.DateTimeField(
                auto_now=True,
                verbose_name='updated time',
            ),
        ),
        migrations.AlterField(
            model_name='product',
            name='updated_time',
            field=models.DateTimeField(
                auto_now=True,
                verbose_name='updated time',
            ),
        ),
    ]