from django.contrib.gis.db import models

from apps.analysis.models.city_model import City


class Zone(models.Model):

    city = models.ForeignKey(
        City,
        on_delete=models.CASCADE,
        related_name="zones"
    )

    temperature = models.FloatField()

    vegetation = models.FloatField()

    population_density = models.FloatField()

    building_density = models.FloatField()

    uhi_score = models.FloatField()

    risk = models.CharField(max_length=50)

    # REAL GIS polygon field
    boundary = models.PolygonField(
        srid=4326,
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.city.name} - {self.risk}"