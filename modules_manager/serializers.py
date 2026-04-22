from rest_framework import serializers

from .models import Module

class ModuleListSerializer(serializers.ModelSerializer):

    class Meta:
        model = Module
        fields = '__all__'



    