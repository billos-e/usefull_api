from rest_framework import serializers
from .models import Session

class StartSerializer(serializers.ModelSerializer):

    class Meta:

        model = Session
        exclude = ['end_time']
        read_only_fields = ['user']

class StopSerializer(serializers.ModelSerializer):
    session_id = serializers.IntegerField(write_only=True, required=True)

    # CHeck for permission

    def validate_end_time(self, value):

        start_time = self.instance.start_time

        if start_time > value:
            raise serializers.ValidationError(
                f'End time must be after start time : {start_time}'
            )

        return value

    class Meta:
        model = Session
        fields = [
            'session_id',
            'user',
            'task_name',
            'start_time',
            'end_time',
            'duration'
        ]
        read_only_fields = [
            'user',
            'task_name',
            'start_time'
        ]

class ListSession(serializers.ModelSerializer):

    class Meta:

        model = Session
        fields = [
            'session_id',
            'task_name',
            'start_time',
            'end_time',
            'duration'
        ]

def convert(time, period):


    match period:
        case 'day': div = 60*60*24
        case 'month': div = 60*60*24*30
        case 'year': div = 60*60*24*365
        case _ : div = 0

    return time / div
    
def validate_period(value:str):

    if not value in ['day', 'month', 'year']:
        raise serializers.ValidationError(
            'Period must be either : "day", "month" or "year"'
        )

class AnalyticsSerializer(serializers.Serializer):

    def retrieve_analyticals(self):
        
        period = self.initial_data['period']
        validate_period(period)

        session_count = self.instance.count()
        total_duration = self.initial_data['total_duration'] 
        converted_duration = convert(total_duration, period)

        return {
            'period' : period,
            'session_count' : session_count,
            'total_duration' : total_duration,
            'converted_duration' : converted_duration
        }