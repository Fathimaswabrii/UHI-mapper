from rest_framework.views import APIView
from rest_framework.response import Response

from apps.analysis.models.city_model import City
from apps.analysis.models.zone_model import Zone


class DashboardView(APIView):

    def get(self, request, city_id):

        city = City.objects.get(id=city_id)

        total_zones = Zone.objects.filter(
            city=city
        ).count()

        high_risk_zones = Zone.objects.filter(
            city=city,
            risk="High"
        ).count()

        data = {

            "city": city.name,

            "average_temperature": city.average_temperature,

            "average_ndvi": city.average_ndvi,

            "average_uhi_score": city.average_uhi_score,

            "risk_level": city.risk_level,

            "total_zones": total_zones,

            "high_risk_zones": high_risk_zones
        }

        return Response(data)