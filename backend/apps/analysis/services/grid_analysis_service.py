import ee

from apps.analysis.services.ndvi_service import calculate_ndvi
from apps.analysis.services.lst_service import calculate_lst
from apps.analysis.services.worldpop_service import get_population_density

from apps.analysis.services.building_service import get_building_density


def analyze_grid(image, polygon,  lat, lon):

    ndvi_image = calculate_ndvi(image)

    lst_image = calculate_lst(image)

    ndvi_data = ndvi_image.reduceRegion(

        reducer=ee.Reducer.mean(),

        geometry=polygon,

        scale=30,

        maxPixels=1e9
    ).getInfo()

    lst_data = lst_image.reduceRegion(

        reducer=ee.Reducer.mean(),

        geometry=polygon,

        scale=30,

        maxPixels=1e9
    ).getInfo()

    vegetation = ndvi_data.get("NDVI", 0)

    temperature = lst_data.get("LST", 0)

    population_density = get_population_density(
    lat,
    lon
    )

    building_density = get_building_density(
    lat,
    lon
    )

    # uhi_score = (
    #     (temperature / 10)
    #     -
    #     vegetation
    # )

    # if uhi_score >= 4:
    #     risk = "High"

    # elif uhi_score >= 2:
    #     risk = "Medium"

    # else:
    #     risk = "Low"

    uhi_score = (

    (temperature / 10)

    +

    (population_density / 1000)

    +

    (building_density / 100)

    -

    vegetation
)

    if uhi_score >= 8:
        risk = "High"
    elif uhi_score >= 5:
        risk = "Medium"
    else:
        risk = "Low"

    return {

    "temperature": round(temperature, 2),

    "vegetation": round(vegetation, 2),

    "population_density": round(population_density, 2),

    "building_density": building_density,

    "uhi_score": round(uhi_score, 2),

    "risk": risk
}