import rasterio


class RasterService:

    @staticmethod
    def get_pixel_value(tif_path, longitude, latitude):

        with rasterio.open(tif_path) as src:

            row, col = src.index(longitude, latitude)

            value = src.read(1)[row, col]

            if value is None:
                return 0

            return float(value)

    @staticmethod
    def get_window_average(
        tif_path,
        longitude,
        latitude,
        size=3
    ):

        with rasterio.open(tif_path) as src:

            row, col = src.index(longitude, latitude)

            window = src.read(
                1,
                window=((row-size, row+size),
                        (col-size, col+size))
            )

            return float(window.mean())