from rest_framework import permissions

class OwnerPermission(permissions.BasePermission):

    message = 'User has not the rights to edit this object'

    def has_object_permission(self, request, view, obj):
        return obj.user == request.user