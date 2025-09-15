from rest_framework import permissions

class IsAuthorOrReadOnly(permissions.BasePermission):
    def has_edit_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.author == request.user




# SAFE_METHODS --> ReadOnly Methods