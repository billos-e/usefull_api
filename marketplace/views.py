from rest_framework import views, generics, permissions, mixins

from modules_manager.permissions import CheckModuleActive
from .models import Product
from .serializers import (
    CreateOrderSerializer,
    CreateProductSerializer,
    ProductSerializer,
    RestockProductSerializer
)

class BaseModuleView(views.APIView):
    
    module_id = 3
    permission_classes = [permissions.IsAuthenticated, CheckModuleActive]

class ListCreateProductView(BaseModuleView, generics.ListCreateAPIView):

    queryset = Product.objects.all()

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def get_serializer_class(self):

        if self.request.method == 'GET':
            return ProductSerializer
        else :
            return CreateProductSerializer

class RestockProduct(
    BaseModuleView, mixins.UpdateModelMixin, 
    generics.GenericAPIView
):

    queryset = Product.objects.all()
    serializer_class = RestockProductSerializer
    lookup_field = 'id'

    def post(self, request, *args, **kwargs):

        return self.partial_update(request, *args, **kwargs)

class CreateOrderView(BaseModuleView, generics.CreateAPIView):

    serializer_class = CreateOrderSerializer

    def perform_create(self, serializer):
        
        current_user = self.request.user
        serializer.save(buyer=current_user)


