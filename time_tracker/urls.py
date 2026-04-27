
from django.urls import path
from rest_framework.routers import SimpleRouter

from .views import (
    # ListSessionView,
    # StartSessionView,
    # StopSessionView,
    # DeleteSessionView,
    SessionViewSet,
    SessionAnalyicView,
)

router = SimpleRouter()
router.register(r'', SessionViewSet)


urlpatterns = [
    # path('', ListSessionView.as_view(), name='list-session'),
    # path('start/', StartSessionView.as_view(), name='start-session'),
    # path('stop/', StopSessionView.as_view(), name='stop-session'),
    # path('<int:id>/', DeleteSessionView.as_view(), name='delete-session'),
    path('analytics/', SessionAnalyicView.as_view(), name='sessions-analytics'),
] 

urlpatterns += router.urls