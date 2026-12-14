from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('products', '0002_auto_20261212_0834'),
    ]

    operations = [
        migrations.RunSQL(
            sql=[
                "ALTER TABLE categories RENAME COLUMN update_time TO updated_time;",
                "ALTER TABLE products RENAME COLUMN update_time TO updated_time;",
            ],
            reverse_sql=[
                "ALTER TABLE categories RENAME COLUMN updated_time TO update_time;",
                "ALTER TABLE products RENAME COLUMN updated_time TO update_time;",
            ],
        ),
    ]