from django.db import models

# Create your models here.

class Asset(models.Model):

    name = models.CharField(max_length=30)
    type = models.CharField(max_length=15)
    current_price = models.FloatField()

class UserAsset(models.Model):

    user = models.ForeignKey('api.User', on_delete=models.SET_NULL, null=True)
    asset = models.ForeignKey(Asset, on_delete=models.SET_NULL, null=True)
    quantity = models.FloatField()
    buy_price = models.FloatField()

    class Meta:
        unique_together = ('user', 'asset')

class Transaction(models.Model):

    BUY = 'buy'
    SELL = 'sell'

    TRANSACTION_TYPE = [
        (BUY, "buy"),
        (SELL, "sell"),
    ]

    user = models.ForeignKey('api.User', on_delete=models.SET_NULL, null=True)
    asset = models.ForeignKey(Asset, on_delete=models.SET_NULL, null=True)
    quantity = models.FloatField()
    type = models.CharField(choices=TRANSACTION_TYPE, max_length=4)
    price = models.FloatField()
    date = models.DateTimeField(auto_now_add=True)



