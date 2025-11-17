from rest_framework.permissions import BasePermission

class IsStaffOrAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and (
            request.user.role in ['STAFF_ROLE', 'MANAGEMENT_ROLE', 'ADMIN_ROLE']
        )

class IsStaff(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'staff'

class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'administration'

class IsManagementOrAdministrative(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role in ['management', 'administrative']

class IsAdminOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        if request.method in ['GET']:
            return True
        return request.user.is_authenticated and request.user.role in ['ADMIN', 'MANAGEMENT']

class IsProjectLeader(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'project_leader'

class IsValidApiKey(BasePermission):
    def has_permission(self, request, view):
        api_key = request.headers.get('API-Key')
        return api_key == 'valid_api_key'  # Replace with actual API key validation logic

class IsValidBitAuth(BasePermission):
    def has_permission(self, request, view):
        bit_auth = request.headers.get('BitAuth')
        return bit_auth == 'valid_bit_auth'  # Replace with actual BitAuth validation logic

class IsEditor(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'editor'

class IsAdminUser(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'admin'

class CustomPermissionForClientCreation(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.has_perm('app_name.create_client')  # Replace with actual permission check

class GeneralCustomPermissions(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role in ['role1', 'role2']  # Replace with actual role checks