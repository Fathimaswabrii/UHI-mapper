from apps.analysis.services.raster_service import RasterService


class PopulationService:

    WORLDPOP_TIF = "datasets/worldpop/ind_ppp_2020.tif"

    @staticmethod
    def get_population_density(longitude, latitude):

        return RasterService.get_window_average(
            PopulationService.WORLDPOP_TIF,
            longitude,
            latitude
        )