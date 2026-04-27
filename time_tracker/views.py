from rest_framework import generics, permissions
from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response

from modules_manager.permissions import CheckModuleActive
from .models import Session
from .serializers import (
    StartSerializer,
    StopSerializer,
    ListSession,
    AnalyticsSerializer

)

class BaseModuleView:
    
    module_id = 4
    permission_classes = [permissions.IsAuthenticated, CheckModuleActive]


class SessionViewSet(BaseModuleView, ModelViewSet):
    
    queryset = Session.objects.all()
    # serializer_class = SimpleSerialiser


class SessionAnalyicView(BaseModuleView, generics.GenericAPIView):

    serializer_class = AnalyticsSerializer

