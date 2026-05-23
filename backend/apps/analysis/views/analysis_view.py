from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

import ee

from apps.analysis.services.save_analysis_service import save_analysis
from apps.analysis.services.nominatim_service import search_city
from apps.analysis.services.gee_service import get_landsat_image

from apps.analysis.services.ndvi_service import calculate_ndvi
from apps.analysis.services.lst_service import LSTService

from apps.analysis.services.worldpop_service import get_population_density
from apps.analysis.services.osm_service import get_building_density


class CityAnalysisView(APIView):

    def get(self, request):

        city = request.GET.get("city")

        year = int(
            request.GET.get("year", 2025)
        )

        if not city:

            return Response(
                {"error": "City required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Search city
        city_data = search_city(city)

        if not city_data:

            return Response(
                {"error": "City not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        # Coordinates
        lat = float(city_data["lat"])
        lon = float(city_data["lon"])

        # Landsat image
        image = get_landsat_image(lat, lon)

        # NDVI
        ndvi = calculate_ndvi(image)

        # LST
        lst = LSTService.calculate_lst(image)

        # Earth Engine point
        point = ee.Geometry.Point([lon, lat])

        # NDVI value
        ndvi_value = ndvi.reduceRegion(
            reducer=ee.Reducer.mean(),
            geometry=point,
            scale=30
        ).getInfo()

        # LST value
        lst_value = lst.reduceRegion(
            reducer=ee.Reducer.mean(),
            geometry=point,
            scale=30
        ).getInfo()

        # Final extracted values
        vegetation = ndvi_value.get("NDVI", 0)

        temperature = lst_value.get("LST", 0)

        # Population
        population_density = get_population_density(
            lat,
            lon
        )

        # Building density
        building_density = get_building_density(
            city_data["name"]
        )

        # UHI score
        uhi_score = (
            (temperature / 15)
            +
            (population_density / 5000)
            +
            (building_density / 50000)
            -
            (vegetation * 2)
        )

        # Risk classification
        if uhi_score >= 8:
            risk = "High"

        elif uhi_score >= 5:
            risk = "Medium"

        else:
            risk = "Low"

        # Database features
        features = [
            {
                "geometry": {
                    "type": "Point",
                    "coordinates": [lon, lat]
                },
                "properties": {
                    "temperature": round(temperature, 2),
                    "vegetation": round(vegetation, 3),
                    "population_density": round(population_density, 2),
                    "building_density": building_density,
                    "uhi_score": round(uhi_score, 2),
                    "risk": risk
                }
            }
        ]

        # Save analysis
        save_analysis(

            city_name=city_data["name"],

            lat=lat,

            lon=lon,

            year=year,

            avg_temp=temperature,

            avg_ndvi=vegetation,

            avg_uhi=uhi_score,

            risk=risk,

            features=features
        )

        # API response
        return Response({

            "city": city_data["name"],

            "latitude": lat,

            "longitude": lon,

            "ndvi": round(vegetation, 3),

            "lst": round(temperature, 2),

            "population_density": round(population_density, 2),

            "building_density": building_density,

            "uhi_score": round(uhi_score, 2),

            "risk_level": risk
        })