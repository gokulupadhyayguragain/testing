from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAuthenticatedAndActive(BasePermission):
    """
    Allows access only to authenticated AND active  users.
    """
    message="Your account is inactive or you are not authenticated."

    def has_permission(self, request, view):
        return bool(
            request.user and
            request.user.is_authenticated and
            request.user.is_active
        )
    
class IsAdminUser(BasePermission):
    """
    Allows access only to admin/staff users.
    """
    message = "You do not have admin privileges"

    def has_permission(self, request, view):
        return bool(
            request.user and
            request.user.is_authenticated and
            request.user.is_staff
        )
    
class IsOwnerOrAdmin(BasePermission):
    """
    Object-level: only the owner or admin can access/modify.
    """
    message="You do not have permisiion to access this resource."

    def has_object_permission(self, request, view, obj):
        if request.user.is_staff:
            return True
        return obj==request.user
    