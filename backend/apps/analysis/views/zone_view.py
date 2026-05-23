from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view

from apps.analysis.services.nominatim_service import search_city
from apps.analysis.services.zone_service import generate_dummy_zones

from apps.analysis.models.zone_model import Zone
from apps.analysis.serializers.zone_serializer import ZoneSerializer


# EXISTING VIEW
class CityZoneView(APIView):

    def get(self, request):

        city = request.GET.get("city")

        if not city:

            return Response(
                {"error": "City required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        city_data = search_city(city)

        if not city_data:

            return Response(
                {"error": "City not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        lat = float(city_data["lat"])
        lon = float(city_data["lon"])

        zones = generate_dummy_zones(
            lat,
            lon,
            city_data["geojson"]
        )

        return Response(zones)


# NEW GEOJSON API
@api_view(["GET"])
def zone_list(request):

    zones = Zone.objects.all()

    serializer = ZoneSerializer(zones, many=True)

    return Response(serializer.data)