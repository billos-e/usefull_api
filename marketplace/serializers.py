from rest_framework import serializers

from .models import Product, Order

class CreateProductSerializer(serializers.ModelSerializer):

    user = serializers.HiddenField(
        default=serializers.CurrentUserDefault()
    )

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
    product_id = serializers.SerializerMethodField(read_only=True)
    new_stock = serializers.SerializerMethodField(read_only=True)
    restocked_quantity = serializers.SerializerMethodField(read_only=True)

class CreateOrderSerializer(serializers.ModelSerializer):

    buyer = serializers.HiddenField(default=serializers.CurrentUserDefault())
    # seller = serializers.HiddenField(default=serializers.CreateOnlyDefault('product__user'))

    class Meta:

        model = Order
        fields = '__all__'
        read_only_fields = [
            'order_id',
            'buyer',
            'seller',
            'total_price'
            'status',
            'created_at',
        ]
        extra_kwargs = {'quantity': {'min_value': 0}}
        