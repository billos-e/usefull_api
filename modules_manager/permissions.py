from rest_framework import permissions
from rest_framework.exceptions import APIException

class CheckModuleActive(permissions.BasePermission):

    message = "Module is not active for this user"

    def has_permission(self, request, view):
        """
        Check if the module is active for the user
        """
        
        user = request.user

        if not view.module_id:
            print("ERROR : 'module_id' attribute not set in the view class")

            raise APIException(detail = "Module id is not set in the view")
        
        qs = user.user_modules.filter(module__id=view.module_id)
        return qs.exists() and qs.first().active

