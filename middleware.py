from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views import View

class RoleBasedAccessMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        return response

    def process_view(self, request, view_func, view_args, view_kwargs):
        required_roles = getattr(view_func, 'required_roles', None)
        if required_roles:
            user_role = request.user.role if request.user.is_authenticated else None
            if user_role not in required_roles:
                return JsonResponse({'error': 'Forbidden'}, status=403)
        return None

def role_required(*roles):
    def decorator(view_func):
        view_func.required_roles = roles
        return view_func
    return decorator

@method_decorator(role_required('admin', 'client'), name='dispatch')
class DashboardView(View):
    def get(self, request):
        return JsonResponse({'message': 'Welcome to the dashboard'})