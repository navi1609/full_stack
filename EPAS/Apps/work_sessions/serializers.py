from rest_framework import serializers
from .models import WorkSession

class WorkSessionSerializer(serializers.ModelSerializer):

    class Meta:
        model = WorkSession
        fields = [
            'id',
            'start_time',
            'end_time',
            'total_duration',
            'created_at'
        ]
        read_only_fields = ['start_time','end_time', 'total_duration', 'created_at']
