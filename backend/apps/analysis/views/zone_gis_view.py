from rest_framework.generics import ListAPIView

from apps.analysis.models.zone_model import Zone
from apps.analysis.serializers.zone_gis_serializer import ZoneGISSerializer


class ZoneGISView(ListAPIView):

    serializer_class = ZoneGISSerializer

    queryset = Zone.objects.exclude(boundary=None)