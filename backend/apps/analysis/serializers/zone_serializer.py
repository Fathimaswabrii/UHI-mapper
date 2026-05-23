from rest_framework import serializers

from apps.analysis.models.zone_model import Zone


class ZoneSerializer(serializers.ModelSerializer):

    boundary = serializers.SerializerMethodField()

    class Meta:

        model = Zone

        fields = [
            "id",
            "temperature",
            "vegetation",
            "population_density",
            "building_density",
            "uhi_score",
            "risk",
            "boundary",
        ]

    def get_boundary(self, obj):

        if obj.boundary:
            return obj.boundary.geojson

        return None