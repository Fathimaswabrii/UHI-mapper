from django.contrib import admin

from apps.analysis.models.city_model import City
from apps.analysis.models.zone_model import Zone


admin.site.register(City)
admin.site.register(Zone)
