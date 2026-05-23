from django.contrib.gis.geos import Point
from django.contrib.gis.measure import D

from rest_framework.response import Response
from rest_framework.views import APIView

from apps.analysis.models.zone_model import Zone
from apps.analysis.serializers.zone_gis_serializer import ZoneGISSerializer


class NearbyZonesView(APIView):

    def get(self, request):

        lat = request.GET.get("lat")
        lng = request.GET.get("lng")
        radius = request.GET.get("radius", 5)

        if not lat or not lng:
            return Response({
                "error": "lat and lng required"
            }, status=400)

        user_location = Point(
            float(lng),
            float(lat),
            srid=4326
        )

        zones = Zone.objects.filter(
            boundary__distance_lte=(
                user_location,
                D(km=float(radius))
            )
        )

        serializer = ZoneGISSerializer(
            zones,
            many=True
        )

        return Response(serializer.data)