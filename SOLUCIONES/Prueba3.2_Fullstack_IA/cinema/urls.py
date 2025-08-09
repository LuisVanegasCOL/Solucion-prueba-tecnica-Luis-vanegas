from django.urls import path
from . import views

urlpatterns = [
    # Películas
    path('movies/', views.get_movies, name='get_movies'),
    path('movies/<int:movie_id>/', views.get_movie_detail, name='get_movie_detail'),
    path('movies/<int:movie_id>/sessions/', views.get_movie_sessions, name='get_movie_sessions'),
    
    # Sesiones y asientos
    path('sessions/<int:session_id>/seats/', views.get_session_seats, name='get_session_seats'),
    
    # Entradas
    path('tickets/purchase/', views.purchase_ticket, name='purchase_ticket'),
    path('tickets/<str:booking_reference>/', views.get_ticket_info, name='get_ticket_info'),
    
    # Sistema
    path('status/', views.api_status, name='api_status'),
]
