from django.contrib.gis.geos import Point

from apps.analysis.models.city_model import City
from apps.analysis.models.zone_model import Zone


def save_analysis(
    city_name,
    lat,
    lon,
    year,
    avg_temp,
    avg_ndvi,
    avg_uhi,
    risk,
    features
):

    city_obj = City.objects.create(

        name=city_name,

        latitude=lat,

        longitude=lon,

        year=year,

        average_temperature=avg_temp,

        average_ndvi=avg_ndvi,

        average_uhi_score=avg_uhi,

        risk_level=risk
    )

    for feature in features:

        props = feature["properties"]

        geometry = feature["geometry"]

        coords = geometry["coordinates"]

        point = Point(
            coords[0],
            coords[1],
            srid=4326
        )

        Zone.objects.create(

            city=city_obj,

            temperature=props["temperature"],

            vegetation=props["vegetation"],

            population_density=props["population_density"],

            building_density=props["building_density"],

            uhi_score=props["uhi_score"],

            risk=props["risk"],

            boundary=point.buffer(0.01)
        )

    return city_obj