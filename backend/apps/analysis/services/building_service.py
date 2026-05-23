import osmnx as ox


def get_building_density(lat, lon):

    try:

        north = lat + 0.005
        south = lat - 0.005

        east = lon + 0.005
        west = lon - 0.005

        buildings = ox.features_from_bbox(

            north,
            south,
            east,
            west,

            tags={
                "building": True
            }
        )

        count = len(buildings)

        return count

    except Exception:

        return 0