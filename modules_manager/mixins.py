from .permissions import CheckModuleActive

from rest_framework.permissions import IsAuthenticated
from rest_framework import views

class BaseModuleMixin(views.APIView):
    
    module_id = None

    permission_classes = [IsAuthenticated, CheckModuleActive]