from django.contrib.gis.geos import Point
from django.contrib.gis.measure import D

from apps.analysis.models.zone_model import Zone


def get_nearby_zones(latitude, longitude, distance_km=5):

    point = Point(longitude, latitude, srid=4326)

    zones = Zone.objects.filter(
        boundary__distance_lte=(point, D(km=distance_km))
    )

    return zones


def get_intersecting_zones(polygon):

    zones = Zone.objects.filter(
        boundary__intersects=polygon
    )

    return zones


def get_containing_zones(point):

    zones = Zone.objects.filter(
        boundary__contains=point
    )

    return zones