from django.db import models

# Create your models here.

class Product(models.Model):

    user = models.ForeignKey('api.User', on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    price = models.FloatField()
    stock = models.PositiveIntegerField()
    min_stock = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

class Order(models.Model):

    order_id = models.BigAutoField(auto_created=True, primary_key=True)
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)
    seller = models.ForeignKey('api.User', on_delete=models.SET_NULL, related_name='selling_orders', null=True) # Product.objects.filter(id=product.id).user)
    buyer = models.ForeignKey('api.User', on_delete=models.SET_NULL, related_name='buying_orders', null=True)
    quantity = models.IntegerField()
    status = models.CharField(max_length=7)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def total_price(self):
        return self.quantity * self.product__price
