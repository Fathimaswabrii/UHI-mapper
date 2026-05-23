def calculate_ndvi(image):

    ndvi = image.normalizedDifference(
        ['SR_B5', 'SR_B4']
    ).rename('NDVI')

    return ndvi