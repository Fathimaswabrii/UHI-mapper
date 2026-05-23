import random

from django.contrib.gis.geos import Polygon

from apps.analysis.models.zone_model import Zone
from apps.analysis.models.city_model import City

from apps.analysis.services.uhi_service import UHIService


def generate_dummy_zones(lat, lon, geojson):

    city, _ = City.objects.get_or_create(
        name=geojson["display_name"],
        defaults={
            "latitude": lat,
            "longitude": lon,
            "year": 2025,
        }
    )

    created_zones = []

    for i in range(5):

        offset = 0.01 * i

        polygon = Polygon((
            (lon + offset, lat + offset),
            (lon + 0.01 + offset, lat + offset),
            (lon + 0.01 + offset, lat + 0.01 + offset),
            (lon + offset, lat + 0.01 + offset),
            (lon + offset, lat + offset),
        ))

        temperature = round(random.uniform(28, 42), 2)

        vegetation = round(random.uniform(0.1, 0.9), 2)

        population_density = round(
            random.uniform(1000, 10000),
            2
        )

        building_density = round(
            random.uniform(10, 80),
            2
        )

        uhi_score = UHIService.calculate_uhi_score(
            temperature,
            vegetation,
            population_density,
            building_density
        )

        risk = UHIService.get_risk_level(uhi_score)

        zone = Zone.objects.create(
            city=city,
            temperature=temperature,
            vegetation=vegetation,
            population_density=population_density,
            building_density=building_density,
            uhi_score=uhi_score,
            risk=risk,
            boundary=polygon
        )

        created_zones.append({
            "id": zone.id,
            "risk": risk,
            "uhi_score": uhi_score,
        })

    return created_zones