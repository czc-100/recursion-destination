from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    BranchesViewSet,
    GetActiveStaff,
    GetChargeableHours,
    NewClientUserView,
    NewClientView,
    CurrencyViewSet,
    SchedulesViewSet,
    WipitView,
    TaskViewSet,
    TimeView,
    ReportsView,
    InvoiceLineViewSet,
    InvoiceViewSet,
    ClientListView,
    BitauthUserDataView,
    JobSourceViewSet,
)

router = DefaultRouter()
router.register(r'branches', BranchesViewSet)
router.register(r'currencies', CurrencyViewSet)
router.register(r'schedules', SchedulesViewSet)
router.register(r'tasks', TaskViewSet)
router.register(r'invoice_lines', InvoiceLineViewSet)
router.register(r'invoices', InvoiceViewSet)
router.register(r'job_sources', JobSourceViewSet)

urlpatterns = [
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('api/v1/staff/active/', GetActiveStaff.as_view(), name='get_active_staff'),
    path('api/v1/staff/chargeable-hours/', GetChargeableHours.as_view(), name='get_chargeable_hours'),
    path('api/new_client_user/', NewClientUserView.as_view(), name='new_client_user'),
    path('api/new_client/', NewClientView.as_view(), name='new_client'),
    path('api/v1/wipit/', WipitView.as_view(), name='wipit'),
    path('api/v1/clients/', ClientListView.as_view(), name='client_list'),
    path('api/v1/reports/', ReportsView.as_view(), name='reports'),
    path('api/v1/bitauth_userdata/', BitauthUserDataView.as_view(), name='bitauth_user_data'),
    path('api/v1/time/', TimeView.as_view(), name='time'),
    path('', include(router.urls)),
]