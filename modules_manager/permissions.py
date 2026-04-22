from rest_framework import permissions

class CheckModuleActive(permissions.BasePermission):

    message = "Module is not active for this user"

    def has_permission(self, request, view):
        """
        Check if the module is active for the user
        """
        
        user = request.user

        if not view.module_id:
            self.message = "Module id is not set in the view"

            return False
        
        qs = user.user_modules.filter(module__id=view.module_id)
        return qs.exists() and qs.first().active
    


