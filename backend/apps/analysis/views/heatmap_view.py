from rest_framework.views import APIView
from rest_framework.response import Response

from apps.analysis.models.zone_model import Zone


class HeatmapView(APIView):

    def get(self, request, city_id):

        zones = Zone.objects.filter(
            city_id=city_id
        )

        features = []

        for zone in zones:

            if zone.risk == "High":
                color = "#ff0000"

            elif zone.risk == "Medium":
                color = "#ff9900"

            else:
                color = "#00cc66"

            feature = {

                "type": "Feature",

                "geometry": zone.polygon,

                "properties": {

                    "temperature": zone.temperature,

                    "vegetation": zone.vegetation,

                    "population_density": zone.population_density,

                    "building_density": zone.building_density,

                    "uhi_score": zone.uhi_score,

                    "risk": zone.risk,

                    "color": color
                }
            }

            features.append(feature)

        geojson = {

            "type": "FeatureCollection",

            "features": features
        }

        return Response(geojson)