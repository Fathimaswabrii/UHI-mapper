from rest_framework import serializers


class DashboardSerializer(serializers.Serializer):

    city = serializers.CharField()

    average_temperature = serializers.FloatField()

    average_ndvi = serializers.FloatField()

    average_uhi_score = serializers.FloatField()

    risk_level = serializers.CharField()

    total_zones = serializers.IntegerField()

    high_risk_zones = serializers.IntegerField()