from rest_framework.urls import path

from .views import (
    ShortenUrlView,
    DeleteLinkView,
    ListLinksView,
    RedirectUrlView
)

urlpatterns = [
    path('shorten/', ShortenUrlView.as_view(), name='shorten-url'),
    path('links/', ListLinksView.as_view(), name='list-links'),
    path('links/<str:id>/', DeleteLinkView.as_view(), name='delete-link'),
    path('s/<str:code>/', RedirectUrlView.as_view(), name='redirect-link')
]