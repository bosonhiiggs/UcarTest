from rest_framework import serializers

from incident.models import Incident


class IncidentSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(source='get_status_display',read_only=True)

    class Meta:
        model = Incident
        fields = (
            'id',
            'message',
            'status',
            'status_display',
            'source',
            'created_at',
        )
        read_only_fields = ('id', 'created_at', 'status_display')


class IncidentUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Incident
        fields = ('status',)
