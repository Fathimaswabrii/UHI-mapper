from rest_framework.views import APIView
from rest_framework.response import Response

from apps.analysis.models.city_model import City
from apps.analysis.serializers.city_serializer import CitySerializer


class CityListView(APIView):

    def get(self, request):

        cities = City.objects.all().order_by("-created_at")

        serializer = CitySerializer(cities, many=True)

        return Response(serializer.data)