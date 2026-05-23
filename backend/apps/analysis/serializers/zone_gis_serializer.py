from rest_framework_gis.serializers import GeoFeatureModelSerializer

from apps.analysis.models.zone_model import Zone


class ZoneGISSerializer(GeoFeatureModelSerializer):

    class Meta:
        model = Zone

        geo_field = "boundary"

        fields = (
            "id",
            "temperature",
            "vegetation",
            "population_density",
            "building_density",
            "uhi_score",
            "risk",
        )