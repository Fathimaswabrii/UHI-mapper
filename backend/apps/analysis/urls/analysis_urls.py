from django.urls import path

from apps.analysis.views.analysis_view import CityAnalysisView
from apps.analysis.views.city_list_view import CityListView
from apps.analysis.views.zone_list_view import ZoneListView
from apps.analysis.views.dashboard_view import DashboardView
from apps.analysis.views.heatmap_view import HeatmapView
from apps.analysis.views.report_view import ReportView
from apps.analysis.views.year_comparison_view import YearComparisonView
from apps.analysis.views.zone_gis_view import ZoneGISView
from apps.analysis.views.spatial_query_view import NearbyZonesView
from apps.analysis.views.spatial_view import zones_by_location
from apps.analysis.views.zone_view import (
    zone_list,
    CityZoneView
)
from apps.analysis.views.analysis_view import CityAnalysisView


urlpatterns = [

    path(
        'city-analysis/',
        CityAnalysisView.as_view()
    ),

    path(
        'cities/',
        CityListView.as_view()
    ),

    path(
        'zones/<int:city_id>/',
        ZoneListView.as_view()
    ),

    path(
        'dashboard/<int:city_id>/',
        DashboardView.as_view()
    ),

    path(
        'heatmap/<int:city_id>/',
        HeatmapView.as_view()
 ),
 
    path(
        'report/<int:city_id>/',
        ReportView.as_view()
    ),

    path(
    'year-comparison/',
    YearComparisonView.as_view()
),

    path(
        'zones-gis/',
        ZoneGISView.as_view()
    ),

    path(
       "nearby-zones/",
       NearbyZonesView.as_view(),
       name="nearby-zones"
),

    path(
        'zones-by-location/',
        zones_by_location,
        name='zones-by-location'
    ),

 path(
        "zones/",
        zone_list,
        name="zone-list"
    ),

  path(
        "city-zones/",
        CityZoneView.as_view(),
        name="city-zones"
    ),

path(
    "uhi/",
    CityAnalysisView.as_view(),
    name="uhi-analysis"
),


]