from rest_framework import viewsets, permissions, mixins
from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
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


class SessionViewSet(
    BaseModuleView, 
    viewsets.GenericViewSet, 
    mixins.CreateModelMixin, 
    mixins.ListModelMixin,
    mixins.DestroyModelMixin
):
    
    queryset = Session.objects.all()

    def get_stop_queryset(self):

        session_id = self.request.data.get('session_id')

        return get_object_or_404(
            Session.objects.all(), 
            session_id=session_id
        )


    def get_queryset(self):
        
        if self.action == 'stop':
            return self.get_stop_queryset()
        
        return Session.objects.all()

    def get_serializer_class(self, *args, **kwargs):

        if self.action == 'start':
            return StartSerializer
        
        elif self.action == 'stop':
            return StopSerializer
       
        elif self.action == 'list':
            return ListSession
        
        elif self.action == 'analytics':
            return AnalyticsSerializer
        

    def perform_create(self, serializer):
        
        current_user = self.request.user
        serializer.save(user=current_user)

    @action(detail=False, methods=['post'])
    def start(self, request, *args, **kwargs):

        qs = Session.objects.filter(user=request.user, end_time=None)

        # if user already have a runing session
        if qs.exists():

            return Response({
                'message' : 'You still have a runing session',
                'session_id' : qs.get().session_id
            }, status=403)
        
        return super().create(request, *args, **kwargs)
    
    @action(detail=False, methods=['post'])
    def stop(self, request, *args, **kwargs):

        session_id = self.request.data.get('session_id')

        instance = get_object_or_404(
            Session.objects.all(), 
            session_id=session_id
        )

        serializer = self.get_serializer(instance, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def analytics(self, request, *args, **kwargs):

        sessions = self.get_queryset()
        period = request.GET.get('period')
        total_duration_seconds = sum(session.duration for session in sessions)

        serializer = self.get_serializer(sessions, data={
            'period' : period,
            'total_duration' : total_duration_seconds
        })

        return Response(serializer.retrieve_analyticals())

