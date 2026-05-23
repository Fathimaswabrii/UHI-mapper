import ee

ee.Initialize()


def get_landsat_image(lat, lon):

    point = ee.Geometry.Point([lon, lat])

    collection = (
        ee.ImageCollection("LANDSAT/LC09/C02/T1_L2")
        .filterBounds(point)
        .filterDate("2024-01-01", "2024-12-31")
        .sort("CLOUD_COVER")
    )

    image = collection.first()

    return image