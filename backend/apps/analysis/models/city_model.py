from django.db import models


class City(models.Model):

    name = models.CharField(max_length=255)

    latitude = models.FloatField()

    longitude = models.FloatField()

    year = models.IntegerField(default=2025)

    average_temperature = models.FloatField(default=0)

    average_ndvi = models.FloatField(default=0)

    average_uhi_score = models.FloatField(default=0)

    risk_level = models.CharField(max_length=50)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.year})"