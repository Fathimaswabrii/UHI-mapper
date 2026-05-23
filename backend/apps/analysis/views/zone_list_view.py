from rest_framework.views import APIView
from rest_framework.response import Response

from apps.analysis.models.zone_model import Zone
from apps.analysis.serializers.zone_serializer import ZoneSerializer


class ZoneListView(APIView):

    def get(self, request, city_id):

        zones = Zone.objects.filter(
            city_id=city_id
        )

        serializer = ZoneSerializer(zones, many=True)

        return Response(serializer.data)