from .permissions import CheckModuleActive

from rest_framework.permissions import IsAuthenticated

class BaseModuleMixin:
    
    module_id = None
    permission_classes = [IsAuthenticated, CheckModuleActive]