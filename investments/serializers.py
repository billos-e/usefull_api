from rest_framework import serializers

from .models import Asset, Transaction, UserAsset

class AssetSerializer(serializers.ModelSerializer):

    class Meta:

        model = Asset
        fields = '__all__'