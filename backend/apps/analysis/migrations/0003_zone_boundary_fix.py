from django.db import migrations
import django.contrib.gis.db.models.fields


class Migration(migrations.Migration):

    dependencies = [
        ('analysis', '0002_city_year'),
    ]

    operations = [
        migrations.AddField(
            model_name='zone',
            name='boundary',
            field=django.contrib.gis.db.models.fields.PolygonField(
                srid=4326,
                null=True,
                blank=True
            ),
        ),
    ]