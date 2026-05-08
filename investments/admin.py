from django.contrib import admin

from investments.models import Asset, Transaction, UserAsset

# Register your models here.
admin.site.register([UserAsset, Asset, Transaction])