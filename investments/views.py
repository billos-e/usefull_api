from django.shortcuts import render
from rest_framework import viewsets

from api.permissions import OwnerPermission
from modules_manager.mixins import BaseModuleMixin
from .serializers import AssetSerializer
from .models import Asset, UserAsset, Transaction

# Create your views here.

class BaseModuleView(BaseModuleMixin):

    module_id = 5

class AssetViewSet(BaseModuleView, viewsets.ModelViewSet):

    queryset = Asset.objects.all()
    serializer_class = AssetSerializer
    lookup_field = 'pk'

    
    
