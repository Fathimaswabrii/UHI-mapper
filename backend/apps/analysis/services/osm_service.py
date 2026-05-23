import osmnx as ox


def get_building_density(city_name):

    try:

        tags = {
            "building": True
        }

        buildings = ox.features_from_place(
            city_name,
            tags
        )

        total_buildings = len(buildings)

        return total_buildings

    except Exception as e:

        print("OSM Error:", e)

        return 0