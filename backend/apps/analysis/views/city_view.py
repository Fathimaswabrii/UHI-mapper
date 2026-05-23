from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from apps.analysis.services.nominatim_service import search_city


class CitySearchView(APIView):

    def get(self, request):

        city = request.GET.get('city')

        if not city:
            return Response(
                {"error": "City is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        data = search_city(city)

        if not data:
            return Response(
                {"error": "City not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(data)