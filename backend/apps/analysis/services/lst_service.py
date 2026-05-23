from apps.analysis.services.raster_service import RasterService


class LSTService:

    @staticmethod
    def calculate_lst(image):

        thermal = image.select('ST_B10')

        lst = thermal.multiply(0.00341802)\
            .add(149.0)\
            .subtract(273.15)\
            .rename('LST')

        return lst