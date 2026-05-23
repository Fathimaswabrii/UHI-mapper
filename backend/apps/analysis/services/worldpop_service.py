import rasterio
import os


BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
        )
    )
)

WORLDPOP_PATH = os.path.join(
    BASE_DIR,
    'datasets',
    'worldpop',
    'ind_ppp_2020.tif'
)


def get_population_density(lat, lon):

    with rasterio.open(WORLDPOP_PATH) as src:

        row, col = src.index(lon, lat)

        population = src.read(1)[row, col]

        if population < 0:
            population = 0

        return float(population)