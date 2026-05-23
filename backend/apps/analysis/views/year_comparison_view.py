from rest_framework.views import APIView
from rest_framework.response import Response

from apps.analysis.models.city_model import City


class YearComparisonView(APIView):

    def get(self, request):

        city_name = request.GET.get('city')

        cities = City.objects.filter(
            name__icontains=city_name
        ).order_by('year')

        results = []

        for city in cities:

            results.append({

                "year": city.year,

                "temperature": city.average_temperature,

                "ndvi": city.average_ndvi,

                "uhi_score": city.average_uhi_score,

                "risk_level": city.risk_level
            })

        return Response(results)