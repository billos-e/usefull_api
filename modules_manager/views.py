from django.shortcuts import get_object_or_404

from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.generics import ListAPIView

from .models import (
    Module,
    UserModule
)
from .serializers import (
    ModuleListSerializer
)

# Create your views here.

class ModuleListView(ListAPIView):
    """
    Retrieve modules list
    """

    queryset=Module.objects.all()
    serializer_class = ModuleListSerializer

class ToogleModuleActivationView(APIView):
    """
    Perform module activation or deactivation
    """

    def post(self, request, module_id, active):

        user = request.user
        module = get_object_or_404(Module, pk=module_id)

        print(user)

        _ = UserModule.objects.update_or_create(
            user=user,
            module=module,
            defaults={'active' : active}
        )

        return Response({
            "message" : "Module " + ("" if active else "de") + "activated"
        })
