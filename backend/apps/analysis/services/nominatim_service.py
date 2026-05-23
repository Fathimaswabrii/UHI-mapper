import requests


def search_city(city):

    url = "https://nominatim.openstreetmap.org/search"

    params = {

        "q": city,

        "format": "json",

        "polygon_geojson": 1,

        "limit": 1
    }

    headers = {

        "User-Agent": "uhi-mapper"
    }

    response = requests.get(

        url,

        params=params,

        headers=headers
    )

    data = response.json()

    if not data:

        return None

    city_data = data[0]

    return {

        "name": city_data.get("display_name"),

        "lat": city_data.get("lat"),

        "lon": city_data.get("lon"),

        "geojson": city_data.get("geojson")
    }