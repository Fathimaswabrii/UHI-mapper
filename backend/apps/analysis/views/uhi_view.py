from rest_framework.decorators import api_view
from rest_framework.response import Response

from apps.analysis.services.uhi_service import UHIService


@api_view(["GET"])
def uhi_analysis(request):

    lat = request.GET.get("lat")
    lon = request.GET.get("lon")

    if not lat or not lon:

        return Response({
            "error": "lat and lon required"
        }, status=400)

    result = UHIService.calculate_uhi(
        float(lon),
        float(lat)
    )

    return Response(result)