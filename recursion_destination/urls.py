from django.urls import path
from .views import handler403

urlpatterns = [
    path('403/', handler403, name='handler403'),
]