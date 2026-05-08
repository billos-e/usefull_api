from django.db import transaction
from django.db.models.query import F
from rest_framework import serializers

from .models import Asset, Transaction, UserAsset

class AssetSerializer(serializers.ModelSerializer):

    class Meta:

        model = Asset
        fields = '__all__'

class BuyAssetSerializer(serializers.ModelSerializer):

    def validate(self, attrs):
        
        current_user = self.context['request'].user
        order = UserAsset.objects.filter(user=current_user, asset=attrs['asset'])

        if (
            order and 
            order.get().quantity > 0 and 
            order.get().buy_price != attrs['asset'].current_price
        ):
            raise serializers.ValidationError({
                'asset' : 'Cannot increment investment with different price'
            })
        
        return attrs
    
    @transaction.atomic
    def create(self, validated_data):

        price = validated_data['asset'].current_price

        obj, created = UserAsset.objects.get_or_create(
            user = validated_data['user'],
            asset = validated_data['asset'],
            defaults={
                'quantity' : validated_data['quantity'],
                'buy_price' : price
            }
        )

        if not created:
            obj.quantity += validated_data['quantity']
            obj.buy_price = price
        
            obj.save()
        
        validated_data['price'] = price
        validated_data['type'] = 'buy'

        return super().create(validated_data)

    class Meta:
        
        model = Transaction
        fields = '__all__'
        read_only_fields = ['price', 'type', 'user']
        extra_kwargs = {'quantity': {'min_value': 0}}
        

class SellAssetSerializer(serializers.ModelSerializer):

    gain = serializers.SerializerMethodField(read_only=True)

    def validate(self, attrs):
        
        current_user = self.context['request'].user
        order = UserAsset.objects.filter(user=current_user, asset=attrs['asset'])

        if not order:
            raise serializers.ValidationError({
                'asset' : "Cannot sell asset that you did't buy"
            })
        
        asset_quantity = order.get().quantity

        if asset_quantity < attrs['quantity']:
            raise serializers.ValidationError({
                'quantity' : f"Cannot sell more than {asset_quantity} asset unit"
            })
        
        return attrs
    
    @transaction.atomic
    def create(self, validated_data):

        UserAsset.objects.filter(
            user = validated_data['user'],
            asset = validated_data['asset'],
        ).update(quantity=F('quantity') - validated_data['quantity'])

        validated_data['price'] = validated_data['asset'].current_price
        validated_data['type'] = 'sell'

        return super().create(validated_data)
    
    def get_gain(self, obj):

        user_asset = UserAsset.objects.get(
            user = self.context['request'].user,
            asset = self.validated_data['asset'],
        )

        print({
            'initial_quant' : user_asset.quantity ,
            'buy_brice' : user_asset.buy_price,
            'sell_quant' : self.validated_data['quantity'],
            'sell_price' : self.validated_data['asset'].current_price,
        })

        return (
            self.validated_data['quantity'] * self.validated_data['asset'].current_price
            - 
            self.validated_data['quantity'] * user_asset.buy_price
        )

    class Meta:
        
        model = Transaction
        fields = ['id', 'user', 'asset', 'quantity', 'type', 'gain', 'date']
        read_only_fields = ['type','user']
        extra_kwargs = {'quantity': {'min_value': 0}}