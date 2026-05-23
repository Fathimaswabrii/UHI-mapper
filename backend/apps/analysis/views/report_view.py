from io import BytesIO

from django.http import FileResponse

from rest_framework.views import APIView

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet

from apps.analysis.models.city_model import City
from apps.analysis.models.zone_model import Zone


class ReportView(APIView):

    def get(self, request, city_id):

        city = City.objects.get(id=city_id)

        zones = Zone.objects.filter(city=city)

        buffer = BytesIO()

        doc = SimpleDocTemplate(buffer)

        styles = getSampleStyleSheet()

        elements = []

        # Title
        title = Paragraph(
            f"Urban Heat Island Report - {city.name}",
            styles['Title']
        )

        elements.append(title)

        elements.append(Spacer(1, 20))

        # City details
        details = f"""
        <b>Latitude:</b> {city.latitude}<br/>
        <b>Longitude:</b> {city.longitude}<br/>
        <b>Average Temperature:</b> {round(city.average_temperature, 2)} °C<br/>
        <b>Average NDVI:</b> {round(city.average_ndvi, 3)}<br/>
        <b>Average UHI Score:</b> {round(city.average_uhi_score, 2)}<br/>
        <b>Risk Level:</b> {city.risk_level}<br/>
        <b>Total Zones:</b> {zones.count()}<br/>
        """

        paragraph = Paragraph(
            details,
            styles['BodyText']
        )

        elements.append(paragraph)

        elements.append(Spacer(1, 20))

        # Recommendations
        recommendations = """

        <b>Recommended Actions:</b><br/><br/>

        • Increase urban tree coverage<br/>
        • Develop green roofs and parks<br/>
        • Reduce concrete-dense surfaces<br/>
        • Improve water body conservation<br/>
        • Introduce cool roofing materials<br/>

        """

        recommendation_paragraph = Paragraph(
            recommendations,
            styles['BodyText']
        )

        elements.append(recommendation_paragraph)

        # Build PDF
        doc.build(elements)

        buffer.seek(0)

        return FileResponse(
            buffer,
            as_attachment=True,
            filename=f"{city.name}_UHI_Report.pdf"
        )