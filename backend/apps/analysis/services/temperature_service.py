from apps.analysis.services.raster_service import RasterService


class TemperatureService:

    TEMPERATURE_TIF = "datasets/temperature/india_lst.tif"

    @staticmethod
    def get_temperature(longitude, latitude):

        return RasterService.get_pixel_value(
            TemperatureService.TEMPERATURE_TIF,
            longitude,
            latitude
        )