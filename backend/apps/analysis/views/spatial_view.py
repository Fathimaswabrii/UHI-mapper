from rest_framework.decorators import api_view
from rest_framework.response import Response

from django.contrib.gis.geos import Point

from apps.analysis.models.zone_model import Zone


@api_view(["GET"])
def zones_by_location(request):

    lat = request.GET.get("lat")
    lon = request.GET.get("lon")

    if not lat or not lon:
        return Response({
            "error": "lat and lon required"
        }, status=400)

    point = Point(float(lon), float(lat), srid=4326)

    zones = Zone.objects.filter(
        boundary__contains=point
    )

    data = []

    for zone in zones:
        data.append({
            "city": zone.city.name,
            "risk": zone.risk,
            "uhi_score": zone.uhi_score,
        })

    return Response(data)