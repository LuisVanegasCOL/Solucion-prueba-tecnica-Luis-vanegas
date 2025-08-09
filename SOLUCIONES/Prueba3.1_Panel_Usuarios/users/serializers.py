from rest_framework import serializers
from .models import User, Preference
import requests


class PreferenceSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Preference"""
    
    class Meta:
        model = Preference
        fields = ['value']


class UserSerializer(serializers.ModelSerializer):
    """Serializer para el modelo User con validaciones personalizadas"""
    preferences = serializers.ListField(
        child=serializers.CharField(max_length=50),
        write_only=True,
        required=False,
        allow_empty=True
    )
    preferences_list = serializers.ReadOnlyField()
    
    class Meta:
        model = User
        fields = ['id', 'name', 'email', 'affiliate', 'preferences', 'preferences_list', 'created_at']
        read_only_fields = ['id', 'created_at']

    def validate_email(self, value):
        """Validación personalizada para email único"""
        if self.instance:
            # Si estamos actualizando, excluir el usuario actual
            if User.objects.filter(email=value).exclude(pk=self.instance.pk).exists():
                raise serializers.ValidationError("Ya existe un usuario con este correo electrónico.")
        else:
            # Si estamos creando, verificar que no exista
            if User.objects.filter(email=value).exists():
                raise serializers.ValidationError("Ya existe un usuario con este correo electrónico.")
        return value

    def validate_name(self, value):
        """Validación personalizada para nombre único"""
        if self.instance:
            # Si estamos actualizando, excluir el usuario actual
            if User.objects.filter(name=value).exclude(pk=self.instance.pk).exists():
                raise serializers.ValidationError("Ya existe un usuario con este nombre.")
        else:
            # Si estamos creando, verificar que no exista
            if User.objects.filter(name=value).exists():
                raise serializers.ValidationError("Ya existe un usuario con este nombre.")
        return value

    def validate_preferences(self, preferences):
        """Validación de preferencias según reglas de negocio"""
        if not preferences:
            return preferences

        # Convertir a números si son numéricos, mantener como string si no
        numeric_prefs = []
        non_numeric_prefs = []
        
        for pref in preferences:
            try:
                numeric_prefs.append(int(pref))
            except ValueError:
                non_numeric_prefs.append(pref)

        # Si hay preferencias numéricas, validar reglas
        if numeric_prefs:
            # Verificar duplicados
            if len(numeric_prefs) != len(set(numeric_prefs)):
                raise serializers.ValidationError("No se permiten preferencias duplicadas.")
            
            # Verificar que haya al menos una par y una impar
            has_even = any(num % 2 == 0 for num in numeric_prefs)
            has_odd = any(num % 2 == 1 for num in numeric_prefs)
            
            if not (has_even and has_odd):
                raise serializers.ValidationError("Debe haber al menos una preferencia par y una impar.")

        return preferences

    def validate(self, data):
        """Validación con API externa si el usuario es válido"""
        # Preparar datos para la API externa
        api_data = {
            "name": data.get('name'),
            "email": data.get('email'),
            "preferences": data.get('preferences', []),
            "affiliate": str(data.get('affiliate', False)).lower()
        }

        try:
            # Llamar a la API externa de validación
            response = requests.post(
                'https://invelonjobinterview.herokuapp.com/api/post_test',
                json=api_data,
                timeout=10
            )
            
            if response.status_code != 200:
                try:
                    error_data = response.json()
                    if 'error' in error_data:
                        raise serializers.ValidationError(f"Error de validación: {error_data['error']}")
                except:
                    raise serializers.ValidationError("Error de validación en el servidor externo.")
                    
        except requests.exceptions.RequestException:
            # Si la API externa no está disponible, continuar con validación local
            pass

        return data

    def create(self, validated_data):
        """Crear usuario con sus preferencias"""
        preferences_data = validated_data.pop('preferences', [])
        user = User.objects.create(**validated_data)
        
        # Crear preferencias asociadas
        for pref_value in preferences_data:
            Preference.objects.create(user=user, value=str(pref_value))
            
        return user

    def update(self, instance, validated_data):
        """Actualizar usuario y sus preferencias"""
        preferences_data = validated_data.pop('preferences', None)
        
        # Actualizar campos del usuario
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        
        # Actualizar preferencias si se proporcionaron
        if preferences_data is not None:
            # Eliminar preferencias existentes
            instance.preferences.all().delete()
            # Crear nuevas preferencias
            for pref_value in preferences_data:
                Preference.objects.create(user=instance, value=str(pref_value))
                
        return instance


class UserListSerializer(serializers.ModelSerializer):
    """Serializer simplificado para listado de usuarios"""
    preferences = serializers.SerializerMethodField()
    
    class Meta:
        model = User
        fields = ['id', 'name', 'email', 'affiliate', 'preferences']

    def get_preferences(self, obj):
        """Retorna preferencias ordenadas alfabéticamente"""
        return sorted(obj.preferences_list)
