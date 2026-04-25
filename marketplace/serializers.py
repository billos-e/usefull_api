from django.db import transaction
from rest_framework import serializers

from .models import Product, Order

class CreateProductSerializer(serializers.ModelSerializer):

    class Meta:

        model = Product
        fields = '__all__'
        read_only_fields = ['id', 'user', 'created_at']
        extra_kwargs = {'price': {'min_value': 0}}      

class ProductSerializer(serializers.ModelSerializer):

    class Meta:

        model = Product
        fields = ['id', 'name', 'price', 'stock', 'min_stock']

class RestockProductSerializer(serializers.Serializer):

    quantity = serializers.IntegerField(write_only=True)
    product_id = serializers.SerializerMethodField()
    new_stock = serializers.SerializerMethodField()
    restocked_quantity = serializers.SerializerMethodField()

    def validate_quantity(self, value):

        min_stock = self.instance.min_stock
        
        if value < min_stock:
            raise serializers.ValidationError(
                f'Restock quantity must be greater than min value : {min_stock}'
            )
        
        return value
    
    def update(self, instance, validated_data):
        
        instance.stock += validated_data['quantity']
        instance.save()

        return instance

    def get_product_id(self, obj):
        return obj.id
    
    def get_new_stock(self, obj):
        return obj.stock
    
    def get_restocked_quantity(self, obj):
        return self.validated_data['quantity']

class CreateOrderSerializer(serializers.ModelSerializer):

    class Meta:

        model = Order
        fields = ['order_id', 'product', 'quantity','buyer','seller','total_price','status','created_at',]
        read_only_fields = [
            'order_id',
            'buyer',
            'seller',
            'total_price',
            'status',
            'created_at',
        ]
        extra_kwargs = {'quantity': {'min_value': 0}}     
    
    def validate_quantity(self, value):

        product_id = self.initial_data.get('product')

        stock = Product.objects.get(pk=product_id).stock
        if value > stock:
            raise serializers.ValidationError(
                f'Quantity must be less than available stock : {stock}'
            )

        return value
    
    def validate(self, attrs):

        product = attrs['product']
        user = self.context['request'].user 
        
        if product.user == user:
            raise serializers.ValidationError({'product' : 'Cannot buy your own product'})

        return attrs

    @transaction.atomic
    def create(self, validated_data):

        product = validated_data['product']
        validated_data['seller'] = product.user
        validated_data.update({
            'seller' : product.user,
            'status' : 'success'
        })

        product.stock -= validated_data['quantity']
        product.save()

        return super().create(validated_data)
        