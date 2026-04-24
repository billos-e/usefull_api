
from django.urls import include, path

from .views import (
    CreateOrderView,
    ListCreateProductView,
    RestockProduct,
)

extrapattern = [
    path('', ListCreateProductView.as_view()),
    path('<int:id>/restock/', RestockProduct.as_view(), name='restock-product')
]

urlpatterns = [
    path('products/', include(extrapattern)),
    path('orders/', CreateOrderView.as_view(), name='create_order')
]
