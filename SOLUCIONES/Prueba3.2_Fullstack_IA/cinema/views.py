from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from datetime import date, datetime
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import Movie, CinemaHall, MovieSession, Seat, Ticket
from .serializers import (
    MovieSerializer, MovieListSerializer,
    CinemaHallSerializer, MovieSessionSerializer, MovieSessionListSerializer,
    SessionSeatsSerializer, TicketSerializer, TicketListSerializer,
    SeatSerializer
)


@swagger_auto_schema(
    method='get',
    operation_description="Obtener lista de películas en cartelera",
    operation_summary="Películas en Cartelera",
    responses={200: openapi.Response(description="Lista de películas")},
    tags=['Películas']
)
@api_view(['GET'])
def get_movies(request):
    """Obtener todas las películas activas en cartelera"""
    try:
        movies = Movie.objects.filter(is_active=True).order_by('title')
        serializer = MovieListSerializer(movies, many=True)
        
        return Response({
            'movies': serializer.data,
            'count': movies.count()
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response({
            'error': f'Error al obtener películas: {str(e)}'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@swagger_auto_schema(
    method='get',
    operation_description="Obtener detalles de una película específica",
    operation_summary="Detalle de Película",
    responses={200: MovieSerializer, 404: openapi.Response(description="Película no encontrada")},
    tags=['Películas']
)
@api_view(['GET'])
def get_movie_detail(request, movie_id):
    """Obtener detalles completos de una película específica"""
    try:
        movie = get_object_or_404(Movie, id=movie_id, is_active=True)
        serializer = MovieSerializer(movie)
        
        return Response(serializer.data, status=status.HTTP_200_OK)
        
    except Movie.DoesNotExist:
        return Response({
            'error': 'Película no encontrada'
        }, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({
            'error': f'Error al obtener película: {str(e)}'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@swagger_auto_schema(
    method='get',
    operation_description="Obtener sesiones disponibles para una película",
    operation_summary="Sesiones de Película",
    responses={200: openapi.Response(description="Lista de sesiones")},
    tags=['Sesiones']
)
@api_view(['GET'])
def get_movie_sessions(request, movie_id):
    """Obtener sesiones disponibles para una película"""
    try:
        movie = get_object_or_404(Movie, id=movie_id, is_active=True)
        
        # Filtro por fecha si se proporciona
        filter_date = request.GET.get('date')
        sessions_query = MovieSession.objects.filter(
            movie=movie,
            is_active=True,
            date__gte=date.today()
        )
        
        if filter_date:
            try:
                filter_date_obj = datetime.strptime(filter_date, '%Y-%m-%d').date()
                sessions_query = sessions_query.filter(date=filter_date_obj)
            except ValueError:
                return Response({
                    'error': 'Formato de fecha inválido. Use YYYY-MM-DD'
                }, status=status.HTTP_400_BAD_REQUEST)
        
        sessions = sessions_query.order_by('date', 'time')
        
        # Obtener fechas disponibles para esta película
        available_dates = MovieSession.objects.filter(
            movie=movie,
            is_active=True,
            date__gte=date.today()
        ).values_list('date', flat=True).distinct().order_by('date')
        
        # Para evitar objetos anidados (que pueden romper el frontend si se renderizan
        # directamente), devolvemos un serializer de listado con campos planos
        serializer = MovieSessionListSerializer(sessions, many=True)
        
        return Response({
            'sessions': serializer.data,
            'dates_available': [d.strftime('%Y-%m-%d') for d in available_dates]
        }, status=status.HTTP_200_OK)
        
    except Movie.DoesNotExist:
        return Response({
            'error': 'Película no encontrada'
        }, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({
            'error': f'Error al obtener sesiones: {str(e)}'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@swagger_auto_schema(
    method='get',
    operation_description="Obtener asientos disponibles para una sesión específica",
    operation_summary="Asientos de Sesión",
    responses={200: SessionSeatsSerializer},
    tags=['Asientos']
)
@api_view(['GET'])
def get_session_seats(request, session_id):
    """Obtener todos los asientos con su disponibilidad para una sesión específica"""
    try:
        session = get_object_or_404(
            MovieSession, 
            id=session_id, 
            is_active=True,
            date__gte=date.today()
        )
        
        serializer = SessionSeatsSerializer(session)
        
        return Response(serializer.data, status=status.HTTP_200_OK)
        
    except MovieSession.DoesNotExist:
        return Response({
            'error': 'Sesión no encontrada o no disponible'
        }, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({
            'error': f'Error al obtener asientos: {str(e)}'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@swagger_auto_schema(
    method='post',
    operation_description="Comprar entrada para una sesión y asiento específico",
    operation_summary="Comprar Entrada",
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        required=['session_id', 'seat_id', 'customer_name', 'customer_email'],
        properties={
            'session_id': openapi.Schema(type=openapi.TYPE_INTEGER),
            'seat_id': openapi.Schema(type=openapi.TYPE_INTEGER),
            'customer_name': openapi.Schema(type=openapi.TYPE_STRING),
            'customer_email': openapi.Schema(type=openapi.TYPE_STRING, format='email'),
        }
    ),
    responses={201: TicketSerializer},
    tags=['Entradas']
)
@api_view(['POST'])
def purchase_ticket(request):
    """Comprar una entrada para una sesión específica"""
    try:
        serializer = TicketSerializer(data=request.data)
        
        if serializer.is_valid():
            ticket = serializer.save()
            
            return Response({
                'message': 'Entrada comprada exitosamente',
                'ticket': TicketSerializer(ticket).data
            }, status=status.HTTP_201_CREATED)
        else:
            return Response({
                'error': 'Datos de entrada inválidos',
                'details': serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)
            
    except Exception as e:
        return Response({
            'error': f'Error al procesar compra: {str(e)}'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@swagger_auto_schema(
    method='get',
    operation_description="Obtener información de una entrada por referencia de reserva",
    operation_summary="Consultar Entrada",
    responses={200: TicketSerializer},
    tags=['Entradas']
)
@api_view(['GET'])
def get_ticket_info(request, booking_reference):
    """Obtener información de una entrada usando la referencia de reserva"""
    try:
        ticket = get_object_or_404(Ticket, booking_reference=booking_reference)
        serializer = TicketSerializer(ticket)
        
        return Response(serializer.data, status=status.HTTP_200_OK)
        
    except Ticket.DoesNotExist:
        return Response({
            'error': 'Entrada no encontrada'
        }, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({
            'error': f'Error al obtener entrada: {str(e)}'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@swagger_auto_schema(
    method='get',
    operation_description="Verificar el estado de la API del sistema de cine",
    operation_summary="Estado de la API",
    responses={200: openapi.Response(description="Estado de la API")},
    tags=['Sistema']
)
@api_view(['GET'])
def api_status(request):
    """Endpoint para verificar el estado de la API del sistema de cine"""
    try:
        # Estadísticas básicas
        stats = {
            'movies_count': Movie.objects.filter(is_active=True).count(),
            'halls_count': CinemaHall.objects.filter(is_active=True).count(),
            'sessions_count': MovieSession.objects.filter(is_active=True, date__gte=date.today()).count(),
            'tickets_sold': Ticket.objects.filter(status='CONFIRMED').count()
        }
        
        return Response({
            'status': 'active',
            'message': 'Cinema Management API funcionando correctamente',
            'endpoints': {
                'GET /api/cinema/movies/': 'Listar películas',
                'GET /api/cinema/movies/{id}/': 'Detalle de película',
                'GET /api/cinema/movies/{id}/sessions/': 'Sesiones de película',
                'GET /api/cinema/sessions/{id}/seats/': 'Asientos de sesión',
                'POST /api/cinema/tickets/purchase/': 'Comprar entrada',
                'GET /api/cinema/tickets/{reference}/': 'Consultar entrada',
                'GET /api/cinema/status/': 'Estado de la API'
            },
            'statistics': stats
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response({
            'status': 'error',
            'message': f'Error en la API: {str(e)}'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)