from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    path('', views.handle_users, name='handle_users'),  # POST/GET /api/users/
    path('status/', views.api_status, name='api_status'),  # GET /api/users/status/
    path('debug/', views.debug_users, name='debug_users'),  # GET /api/users/debug/
]