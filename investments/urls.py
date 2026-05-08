from rest_framework.urls import path
from rest_framework.routers import DefaultRouter

from .views import AssetViewSet, OrderAssetView

router = DefaultRouter()
router.register(r'assets', AssetViewSet, )

urlpatterns = router.urls

urlpatterns += [
    path('investments/buy/', OrderAssetView.as_view(), { 'buy' : True}, name='buy-asset'),
    path('investments/sell/', OrderAssetView.as_view(), { 'buy' : False}, name='sell-asset')
]