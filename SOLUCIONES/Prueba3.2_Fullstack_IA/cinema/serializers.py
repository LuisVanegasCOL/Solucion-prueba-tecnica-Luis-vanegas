from rest_framework import serializers
from .models import Movie, CinemaHall, MovieSession, Seat, Ticket


class MovieSerializer(serializers.ModelSerializer):
    """Serializer para películas - información completa"""
    sessions_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Movie
        fields = [
            'id', 'title', 'description', 'duration_minutes', 
            'genre', 'director', 'rating', 'release_date',
            'poster_url', 'trailer_url', 'is_active', 
            'created_at', 'sessions_count'
        ]
        read_only_fields = ['id', 'created_at', 'sessions_count']
    
    def get_sessions_count(self, obj):
        """Obtener número de sesiones activas para esta película"""
        return obj.sessions.filter(is_active=True).count()


class MovieListSerializer(serializers.ModelSerializer):
    """Serializer simplificado para listado de películas"""
    sessions_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Movie
        fields = [
            'id', 'title', 'duration_minutes', 'genre', 
            'rating', 'poster_url', 'is_active', 'sessions_count'
        ]
    
    def get_sessions_count(self, obj):
        return obj.sessions.filter(is_active=True).count()


class CinemaHallSerializer(serializers.ModelSerializer):
    """Serializer para salas de cine"""
    class Meta:
        model = CinemaHall
        fields = [
            'id', 'name', 'total_seats', 'rows', 
            'seats_per_row', 'is_active', 'created_at'
        ]
        read_only_fields = ['id', 'created_at', 'total_seats']


class SeatSerializer(serializers.ModelSerializer):
    """Serializer para asientos individuales"""
    seat_display = serializers.SerializerMethodField()
    
    class Meta:
        model = Seat
        fields = ['id', 'row', 'number', 'is_available', 'seat_display']
        read_only_fields = ['id', 'seat_display']
    
    def get_seat_display(self, obj):
        """Representación visual del asiento (ej: A1, B5)"""
        return f"{obj.row}{obj.number}"


class MovieSessionSerializer(serializers.ModelSerializer):
    """Serializer para sesiones de películas"""
    movie = MovieListSerializer(read_only=True)
    cinema_hall = CinemaHallSerializer(read_only=True)
    movie_id = serializers.IntegerField(write_only=True)
    cinema_hall_id = serializers.IntegerField(write_only=True)
    sold_seats = serializers.ReadOnlyField()
    is_sold_out = serializers.ReadOnlyField()
    
    class Meta:
        model = MovieSession
        fields = [
            'id', 'movie', 'cinema_hall', 'date', 'time', 'price',
            'available_seats', 'sold_seats', 'is_sold_out', 'is_active',
            'created_at', 'movie_id', 'cinema_hall_id'
        ]
        read_only_fields = ['id', 'created_at', 'sold_seats', 'is_sold_out']


class MovieSessionListSerializer(serializers.ModelSerializer):
    """Serializer simplificado para listado de sesiones"""
    movie_title = serializers.CharField(source='movie.title', read_only=True)
    cinema_hall_name = serializers.CharField(source='cinema_hall.name', read_only=True)
    
    class Meta:
        model = MovieSession
        fields = [
            'id', 'movie_title', 'cinema_hall_name', 'date', 
            'time', 'price', 'available_seats', 'is_active'
        ]


class SessionSeatsSerializer(serializers.ModelSerializer):
    """Serializer para obtener asientos de una sesión específica
    Devuelve campos planos para evitar objetos anidados que rompan el render del frontend.
    """
    seats = serializers.SerializerMethodField()
    movie_title = serializers.CharField(source='movie.title', read_only=True)
    cinema_hall_name = serializers.CharField(source='cinema_hall.name', read_only=True)
    movie_id = serializers.IntegerField(source='movie.id', read_only=True)
    cinema_hall_id = serializers.IntegerField(source='cinema_hall.id', read_only=True)

    class Meta:
        model = MovieSession
        fields = [
            'id', 'movie_id', 'movie_title', 'cinema_hall_id', 'cinema_hall_name',
            'date', 'time', 'price', 'available_seats', 'seats'
        ]

    def get_seats(self, obj):
        """Obtener todos los asientos de la sala con su disponibilidad para esta sesión"""
        # Obtener asientos ocupados en esta sesión
        occupied_seats = Ticket.objects.filter(
            session=obj,
            status='CONFIRMED'
        ).values_list('seat_id', flat=True)
        
        # Obtener todos los asientos de la sala
        all_seats = Seat.objects.filter(cinema_hall=obj.cinema_hall).order_by('row', 'number')
        
        seats_data = []
        for seat in all_seats:
            seat_info = {
                'id': seat.id,
                'row': seat.row,
                'number': seat.number,
                'seat_display': f"{seat.row}{seat.number}",
                'is_available': seat.id not in occupied_seats and seat.is_available,
                'is_occupied': seat.id in occupied_seats
            }
            seats_data.append(seat_info)
        
        return seats_data


class TicketSerializer(serializers.ModelSerializer):
    """Serializer para entradas/tickets"""
    session = MovieSessionListSerializer(read_only=True)
    seat = SeatSerializer(read_only=True)
    session_id = serializers.IntegerField(write_only=True)
    seat_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = Ticket
        fields = [
            'id', 'session', 'seat', 'customer_name', 'customer_email',
            'purchase_date', 'total_price', 'status', 'booking_reference',
            'session_id', 'seat_id'
        ]
        read_only_fields = ['id', 'purchase_date', 'total_price', 'booking_reference']
    
    def validate(self, data):
        """Validaciones personalizadas para la compra de entradas"""
        session = MovieSession.objects.get(id=data['session_id'])
        seat = Seat.objects.get(id=data['seat_id'])
        
        # Verificar que el asiento pertenece a la sala de la sesión
        if seat.cinema_hall != session.cinema_hall:
            raise serializers.ValidationError(
                "El asiento seleccionado no pertenece a la sala de esta sesión."
            )
        
        # Verificar que el asiento esté disponible
        if not seat.is_available:
            raise serializers.ValidationError(
                "El asiento seleccionado no está disponible."
            )
        
        # Verificar que el asiento no esté ya ocupado en esta sesión
        existing_ticket = Ticket.objects.filter(
            session=session,
            seat=seat,
            status='CONFIRMED'
        ).exists()
        
        if existing_ticket:
            raise serializers.ValidationError(
                "Este asiento ya está ocupado para esta sesión."
            )
        
        # Verificar que la sesión tenga asientos disponibles
        if session.available_seats <= 0:
            raise serializers.ValidationError(
                "No hay asientos disponibles para esta sesión."
            )
        
        return data
    
    def create(self, validated_data):
        """Crear entrada y actualizar disponibilidad"""
        session = MovieSession.objects.get(id=validated_data['session_id'])
        seat = Seat.objects.get(id=validated_data['seat_id'])
        
        # Crear el ticket
        ticket = Ticket.objects.create(
            session=session,
            seat=seat,
            customer_name=validated_data['customer_name'],
            customer_email=validated_data['customer_email'],
            total_price=session.price,
            status='CONFIRMED'
        )
        
        # Actualizar disponibilidad de la sesión
        session.available_seats -= 1
        session.save()
        
        return ticket


class TicketListSerializer(serializers.ModelSerializer):
    """Serializer simplificado para listado de entradas"""
    movie_title = serializers.CharField(source='session.movie.title', read_only=True)
    session_date = serializers.DateField(source='session.date', read_only=True)
    session_time = serializers.TimeField(source='session.time', read_only=True)
    seat_display = serializers.SerializerMethodField()
    
    class Meta:
        model = Ticket
        fields = [
            'id', 'booking_reference', 'customer_name', 'movie_title',
            'session_date', 'session_time', 'seat_display', 'total_price',
            'status', 'purchase_date'
        ]
    
    def get_seat_display(self, obj):
        return f"{obj.seat.row}{obj.seat.number}"
