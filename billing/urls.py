from django.urls import path, re_path
from .views import BillingView, LineItemsView

urlpatterns = [
    path('api/v1/billing/', BillingView.as_view(), name='billing'),
    path('api/v1/billing/line-items/', LineItemsView.as_view(), name='line-items'),
]