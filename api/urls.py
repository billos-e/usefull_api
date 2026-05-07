from django.urls import include, path

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView
)
from .views import (
    RegisterView,
    LogoutView
)

urlpatterns = [

    # auth
    path('login/', TokenObtainPairView.as_view(), name='login'),
    path('register/', RegisterView.as_view(), name='register'),
    path('logout/', LogoutView.as_view(), name='logout'),
    
    # token
    path('token/refresh', TokenRefreshView.as_view(), name='token_refresh'),
    path('token/verify', TokenVerifyView.as_view(), name='token_verify'),

    # module
    path('modules/', include('modules_manager.urls')),

    # url shortener
    path('', include('url_short.urls')),

    # wallet
    path('wallet/', include('wallet.urls')),

    # marketplace
    path('', include('marketplace.urls')),

    # time tracker
    path('sessions/', include('time_tracker.urls')),

    # investment tracker
    path('', include('investments.urls')),
]