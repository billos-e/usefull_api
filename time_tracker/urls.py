
from django.urls import path

from .views import (
    ListSessionView,
    StartSessionView,
    StopSessionView,
    DeleteSessionView,
    SessionAnalyicView,
)

url_patterns = [
    path('', ListSessionView.as_view(), name='list-session'),
    path('start/', StartSessionView.as_view(), name='start-session'),
    path('stop/', StopSessionView.as_view(), name='stop-session'),
    path('<int:id>/', DeleteSessionView.as_view(), name='delete-session'),
    path('analytics/', SessionAnalyicView.as_view(), name='sessions-analytics'),
]