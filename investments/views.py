from rest_framework import viewsets, generics, mixins
from rest_framework.response import Response

from api.permissions import OwnerPermission
from modules_manager.mixins import BaseModuleMixin
from .serializers import AssetSerializer, BuyAssetSerializer, SellAssetSerializer
from .models import Asset, UserAsset, Transaction

# Create your views here.

class BaseModuleView(BaseModuleMixin):

    module_id = 5

class AssetViewSet(BaseModuleView, viewsets.ModelViewSet):

    queryset = Asset.objects.all()
    serializer_class = AssetSerializer
    lookup_field = 'pk'

class OrderAssetView(BaseModuleView, generics.CreateAPIView):

    def get_serializer_class(self):
        
        if self.kwargs['buy']:
            return BuyAssetSerializer
        
        else:
            return SellAssetSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user) 
    
    
