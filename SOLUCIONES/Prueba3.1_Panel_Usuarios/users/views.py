from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.http import JsonResponse
from .models import User
from .serializers import UserSerializer, UserListSerializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
import requests


@swagger_auto_schema(
    method='post',
    operation_description="Crear un nuevo usuario con validaciones",
    operation_summary="Crear Usuario",
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        required=['name', 'email', 'preferences'],
        properties={
            'name': openapi.Schema(type=openapi.TYPE_STRING, description='Nombre del usuario'),
            'email': openapi.Schema(type=openapi.TYPE_STRING, format='email', description='Email del usuario'),
            'preferences': openapi.Schema(
                type=openapi.TYPE_STRING, 
                description='Preferencias separadas por comas. Para números: debe incluir al menos un par y un impar sin duplicados'
            ),
            'affiliate': openapi.Schema(
                type=openapi.TYPE_STRING, 
                description='Estado de afiliación ("true"/"false" como string)'
            ),
        },
        example={
            "name": "Luis Vanegas",
            "email": "luis@ejemplo.com",
            "preferences": "1,3,5,8",
            "affiliate": "true"
        }
    ),
    responses={
        201: openapi.Response(
            description="Usuario creado exitosamente",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    'message': openapi.Schema(type=openapi.TYPE_STRING),
                    'user': openapi.Schema(type=openapi.TYPE_OBJECT),
                }
            )
        ),
        400: openapi.Response(
            description="Error de validación",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    'error': openapi.Schema(type=openapi.TYPE_STRING),
                }
            )
        ),
    },
    tags=['Usuarios']
)
@swagger_auto_schema(
    method='get',
    operation_description="Obtener lista de todos los usuarios con sus preferencias",
    operation_summary="Listar Usuarios",
    responses={
        200: openapi.Response(
            description="Lista de usuarios obtenida exitosamente",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    'users': openapi.Schema(
                        type=openapi.TYPE_ARRAY,
                        items=openapi.Schema(
                            type=openapi.TYPE_OBJECT,
                            properties={
                                'name': openapi.Schema(type=openapi.TYPE_STRING),
                                'email': openapi.Schema(type=openapi.TYPE_STRING),
                                'affiliate': openapi.Schema(type=openapi.TYPE_BOOLEAN),
                                'preferences': openapi.Schema(type=openapi.TYPE_ARRAY, items=openapi.Schema(type=openapi.TYPE_STRING)),
                                'created_at': openapi.Schema(type=openapi.TYPE_STRING, format='datetime'),
                            }
                        )
                    )
                }
            )
        ),
        500: openapi.Response(description="Error interno del servidor")
    },
    tags=['Usuarios']
)
@api_view(['POST', 'GET'])
def handle_users(request):
    """
    Endpoint unificado para usuarios:
    - POST: Crear nuevo usuario (implementa post_user)  
    - GET: Obtener lista de usuarios (implementa get_users)
    """
    if request.method == 'POST':
        return post_user_logic(request)
    elif request.method == 'GET':
        return get_users_logic(request)


def post_user_logic(request):
    """
    Lógica para crear un nuevo usuario.
    
    Entrada: JSON con campos:
    - "name": String
    - "email": String  
    - "preferences": String (elementos separados por comas) o List
    - "affiliate": String ("true" o "false") o Boolean
    
    Salida: Dict<key, value> con datos del usuario creado o errores
    """
    try:
        # Procesar los datos de entrada
        data = request.data.copy()
        
        # Convertir preferences de string a lista si es necesario
        if 'preferences' in data and isinstance(data['preferences'], str):
            if data['preferences'].strip():
                # Separar por comas y limpiar espacios
                data['preferences'] = [pref.strip() for pref in data['preferences'].split(',') if pref.strip()]
            else:
                data['preferences'] = []
        
        # Convertir affiliate de string a boolean si es necesario
        if 'affiliate' in data and isinstance(data['affiliate'], str):
            data['affiliate'] = data['affiliate'].lower() == 'true'
        
        # Validar y crear usuario
        serializer = UserSerializer(data=data)
        
        if serializer.is_valid():
            user = serializer.save()
            
            # Retornar datos del usuario creado en formato específico
            response_data = {
                'name': user.name,
                'email': user.email,
                'preferences': user.preferences_list,
                'affiliate': user.affiliate
            }
            
            return Response(response_data, status=status.HTTP_201_CREATED)
        else:
            # Retornar errores de validación
            errors = {}
            for field, field_errors in serializer.errors.items():
                if isinstance(field_errors, list) and field_errors:
                    errors[field] = field_errors[0]  # Tomar el primer error
                else:
                    errors[field] = str(field_errors)
            
            return Response({'error': errors}, status=status.HTTP_400_BAD_REQUEST)
            
    except Exception as e:
        return Response({'error': f'Error interno del servidor: {str(e)}'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


def get_users_logic(request):
    """
    Lógica para obtener la lista de usuarios.
    
    Entrada: Ninguno. Petición GET
    Salida: List<Dict<key, value>> con todos los usuarios
    """
    try:
        users = User.objects.all()
        
        # Serializar usuarios con preferencias ordenadas
        users_data = []
        for user in users:
            user_data = {
                'name': user.name,
                'email': user.email,
                'preferences': sorted(user.preferences_list),  # Ordenadas alfabéticamente
                'affiliate': user.affiliate
            }
            users_data.append(user_data)
        
        # Retornar en el formato específico requerido
        return Response({
            'users': users_data
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response({'error': f'Error interno del servidor: {str(e)}'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@swagger_auto_schema(
    method='get',
    operation_description="Verificar el estado de la API y obtener información de endpoints disponibles",
    operation_summary="Estado de la API",
    responses={
        200: openapi.Response(
            description="Estado de la API",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    'status': openapi.Schema(type=openapi.TYPE_STRING, description='Estado de la API'),
                    'message': openapi.Schema(type=openapi.TYPE_STRING, description='Mensaje descriptivo'),
                    'endpoints': openapi.Schema(
                        type=openapi.TYPE_OBJECT, 
                        description='Lista de endpoints disponibles'
                    ),
                }
            )
        )
    },
    tags=['Sistema']
)
@api_view(['GET'])
def api_status(request):
    """Endpoint para verificar el estado de la API"""
    return JsonResponse({
        'status': 'active',
        'message': 'API de Panel de Usuarios funcionando correctamente',
        'endpoints': {
            'POST /api/users/': 'Crear usuario',
            'GET /api/users/': 'Obtener lista de usuarios'
        }
    })


# Vista adicional para debugging (solo en desarrollo)
@swagger_auto_schema(
    method='get',
    operation_description="Vista de debugging para obtener información detallada de usuarios (solo desarrollo)",
    operation_summary="Debug - Información de Usuarios",
    responses={
        200: openapi.Response(
            description="Información de debugging de usuarios",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    'count': openapi.Schema(type=openapi.TYPE_INTEGER, description='Total de usuarios'),
                    'users': openapi.Schema(
                        type=openapi.TYPE_ARRAY,
                        items=openapi.Schema(type=openapi.TYPE_OBJECT),
                        description='Lista detallada de usuarios'
                    ),
                }
            )
        ),
        500: openapi.Response(description="Error interno del servidor")
    },
    tags=['Debug']
)
@api_view(['GET'])
def debug_users(request):
    """Vista para debugging - mostrar todos los usuarios con detalles completos"""
    try:
        users = User.objects.all()
        serializer = UserListSerializer(users, many=True)
        return Response({
            'count': users.count(),
            'users': serializer.data
        })
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)