from rest_framework import generics, permissions
from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
# from rest_framework.serializers import ValidationError
from django.shortcuts import get_object_or_404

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

    def get_stop_queryset(self):

        session_id = self.request.data.get('session_id')
        
        # if session_id:
        print('ID =>', session_id)

        return get_object_or_404(
            Session.objects.all(), 
            id=session_id
        )

        # else:
        #     raise ValidationError({'session_id' : 'Must fill session_id field'})


    def list(self, request, *args, **kwargs):
        
        self.serializer_class = ListSession
        return super().list(request, *args, **kwargs)

    @action(methods=['post'])
    def start(self, request, *args, **kwargs):

        self.serializer_class = StartSerializer
        return super().create(request, *args, **kwargs)
    
    @action(methods=['post'])
    def stop(self, request, *args, **kwargs):

        self.queryset = self.get_stop_queryset()
        self.serializer_class = StopSerializer

        return super().partial_update(request, *args, **kwargs)
    
    @action()
    def analytics(self, request, *args, **kwargs):

        instance = self.get_object()
        serializer = AnalyticsSerializer(instance, data=request.data)

        serializer.is_valid(raise_exception=True)
        serializer.save()
        
        return Response(serializer.data)

    
# we xill ty first with Viewset way

# class SessionAnalyicView(BaseModuleView, generics.GenericAPIView):

#     queryset = Session.objects.all()
#     serializer_class = AnalyticsSerializer

