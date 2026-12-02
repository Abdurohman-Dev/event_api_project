from rest_framework import permissions

class IsOrganizerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.organizer == request.user   
    
class IsOwnerOrReadOnly(permissions.BasePermission):

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.user == request.user

class IsAdminOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return bool( request.user and request.user.is_staff)
class IsOrganizer(permissions.BasePermission):
    """Allow access only to authenticated users with the 'Organizer' role. """
    def has_permission(self, request, view):
        return bool(
            request.user and request.user.is_authenticated 
            and hasattr(request.user, 'userprofile') 
            and request.user.userprofile.role == 'Organizer'
        )