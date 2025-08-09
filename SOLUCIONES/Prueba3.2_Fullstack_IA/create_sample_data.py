#!/usr/bin/env python
"""
Script para crear datos de ejemplo en el sistema de cine
Ejecutar: python create_sample_data.py
"""

import os
import sys
import django
from datetime import date, time, timedelta, datetime

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cinema_backend.settings')
django.setup()

from cinema.models import Movie, CinemaHall, MovieSession, Seat, Ticket


def create_sample_movies():
    """Crear películas de ejemplo"""
    movies_data = [
        {
            'title': 'Avengers: Endgame',
            'description': 'Los superhéroes restantes deben encontrar una manera de recuperar a sus aliados para un enfrentamiento épico con Thanos.',
            'duration_minutes': 181,
            'genre': 'Acción/Aventura',
            'director': 'Anthony y Joe Russo',
            'rating': 'PG-13',
            'release_date': date(2019, 4, 26),
            'poster_url': 'https://example.com/avengers-endgame-poster.jpg',
            'trailer_url': 'https://example.com/avengers-endgame-trailer.mp4',
            'is_active': True
        },
        {
            'title': 'Spider-Man: No Way Home',
            'description': 'Peter Parker busca la ayuda del Doctor Strange para hacer que todos olviden que es Spider-Man.',
            'duration_minutes': 148,
            'genre': 'Acción/Aventura',
            'director': 'Jon Watts',
            'rating': 'PG-13',
            'release_date': date(2021, 12, 17),
            'poster_url': 'https://example.com/spiderman-nwh-poster.jpg',
            'trailer_url': 'https://example.com/spiderman-nwh-trailer.mp4',
            'is_active': True
        },
        {
            'title': 'Dune',
            'description': 'Paul Atreides, un joven brillante dotado de un destino más grande de lo que puede entender.',
            'duration_minutes': 155,
            'genre': 'Ciencia Ficción',
            'director': 'Denis Villeneuve',
            'rating': 'PG-13',
            'release_date': date(2021, 10, 22),
            'poster_url': 'https://example.com/dune-poster.jpg',
            'trailer_url': 'https://example.com/dune-trailer.mp4',
            'is_active': True
        },
        {
            'title': 'Top Gun: Maverick',
            'description': 'Después de más de treinta años de servicio, Pete "Maverick" Mitchell sigue siendo uno de los mejores pilotos de la Marina.',
            'duration_minutes': 130,
            'genre': 'Acción/Drama',
            'director': 'Joseph Kosinski',
            'rating': 'PG-13',
            'release_date': date(2022, 5, 27),
            'poster_url': 'https://example.com/topgun-maverick-poster.jpg',
            'trailer_url': 'https://example.com/topgun-maverick-trailer.mp4',
            'is_active': True
        },
        {
            'title': 'Encanto',
            'description': 'Una familia extraordinaria vive en una casa mágica en las montañas de Colombia.',
            'duration_minutes': 102,
            'genre': 'Animación/Familiar',
            'director': 'Jared Bush, Byron Howard',
            'rating': 'PG',
            'release_date': date(2021, 11, 24),
            'poster_url': 'https://example.com/encanto-poster.jpg',
            'trailer_url': 'https://example.com/encanto-trailer.mp4',
            'is_active': True
        }
    ]
    
    created_movies = []
    for movie_data in movies_data:
        movie, created = Movie.objects.get_or_create(
            title=movie_data['title'],
            defaults=movie_data
        )
        if created:
            print(f"✅ Película creada: {movie.title}")
        else:
            print(f"ℹ️ Película ya existe: {movie.title}")
        created_movies.append(movie)
    
    return created_movies


def create_sample_halls():
    """Crear salas de ejemplo"""
    halls_data = [
        {'name': 'Sala Premium 1', 'rows': 8, 'seats_per_row': 12},
        {'name': 'Sala Premium 2', 'rows': 10, 'seats_per_row': 14},
        {'name': 'Sala Estándar 1', 'rows': 12, 'seats_per_row': 16},
        {'name': 'Sala Estándar 2', 'rows': 15, 'seats_per_row': 18},
        {'name': 'Sala VIP', 'rows': 6, 'seats_per_row': 8},
    ]
    
    created_halls = []
    for hall_data in halls_data:
        hall, created = CinemaHall.objects.get_or_create(
            name=hall_data['name'],
            defaults=hall_data
        )
        if created:
            print(f"✅ Sala creada: {hall.name} ({hall.total_seats} asientos)")
            # Crear asientos para la sala
            create_seats_for_hall(hall)
        else:
            print(f"ℹ️ Sala ya existe: {hall.name}")
        created_halls.append(hall)
    
    return created_halls


def create_seats_for_hall(hall):
    """Crear asientos para una sala específica"""
    seats_created = 0
    
    for row_num in range(1, hall.rows + 1):
        row_letter = chr(64 + row_num)  # A, B, C, D, ...
        
        for seat_num in range(1, hall.seats_per_row + 1):
            seat, created = Seat.objects.get_or_create(
                cinema_hall=hall,
                row=row_letter,
                number=seat_num,
                defaults={'is_available': True}
            )
            if created:
                seats_created += 1
    
    print(f"   🪑 {seats_created} asientos creados para {hall.name}")


def create_sample_sessions():
    """Crear sesiones de ejemplo"""
    movies = Movie.objects.filter(is_active=True)
    halls = CinemaHall.objects.filter(is_active=True)
    
    if not movies.exists() or not halls.exists():
        print("❌ No hay películas o salas disponibles para crear sesiones")
        return []
    
    # Crear sesiones para los próximos 7 días
    created_sessions = []
    base_date = date.today()
    
    session_times = [
        time(14, 30),  # 2:30 PM
        time(17, 00),  # 5:00 PM
        time(19, 30),  # 7:30 PM
        time(22, 00),  # 10:00 PM
    ]
    
    prices = [8500, 9000, 10500, 9500, 8000]  # Precios en pesos colombianos
    
    for day_offset in range(7):  # 7 días
        session_date = base_date + timedelta(days=day_offset)
        
        for movie in movies[:3]:  # Solo las primeras 3 películas
            for session_time in session_times[:2]:  # Solo 2 horarios por día
                # Asignar sala de manera rotativa
                hall = halls[abs(hash(f"{movie.id}{day_offset}{session_time}")) % len(halls)]
                price = prices[movie.id % len(prices)]
                
                session, created = MovieSession.objects.get_or_create(
                    movie=movie,
                    cinema_hall=hall,
                    date=session_date,
                    time=session_time,
                    defaults={
                        'price': price,
                        'available_seats': hall.total_seats,
                        'is_active': True
                    }
                )
                
                if created:
                    print(f"✅ Sesión creada: {movie.title} - {session_date} {session_time} - {hall.name}")
                    created_sessions.append(session)
                else:
                    print(f"ℹ️ Sesión ya existe: {movie.title} - {session_date} {session_time}")
    
    return created_sessions


def create_sample_tickets():
    """Crear algunas entradas de ejemplo"""
    sessions = MovieSession.objects.filter(is_active=True)
    
    if not sessions.exists():
        print("❌ No hay sesiones disponibles para crear entradas")
        return []
    
    # Datos de clientes de ejemplo
    customers = [
        {'name': 'Juan Pérez', 'email': 'juan.perez@email.com'},
        {'name': 'María García', 'email': 'maria.garcia@email.com'},
        {'name': 'Carlos Rodríguez', 'email': 'carlos.rodriguez@email.com'},
        {'name': 'Ana López', 'email': 'ana.lopez@email.com'},
        {'name': 'Luis Martínez', 'email': 'luis.martinez@email.com'},
    ]
    
    created_tickets = []
    
    # Crear algunas entradas para las primeras sesiones
    for session in sessions[:5]:  # Solo para las primeras 5 sesiones
        # Obtener asientos disponibles para esta sala
        available_seats = Seat.objects.filter(
            cinema_hall=session.cinema_hall,
            is_available=True
        )[:3]  # Máximo 3 entradas por sesión
        
        for i, seat in enumerate(available_seats):
            if i < len(customers):
                customer = customers[i]
                
                ticket, created = Ticket.objects.get_or_create(
                    session=session,
                    seat=seat,
                    defaults={
                        'customer_name': customer['name'],
                        'customer_email': customer['email'],
                        'total_price': session.price,
                        'status': 'CONFIRMED'
                    }
                )
                
                if created:
                    print(f"✅ Entrada creada: {ticket.booking_reference} - {customer['name']}")
                    # Actualizar disponibilidad del asiento
                    seat.is_available = False
                    seat.save()
                    # Reducir asientos disponibles en la sesión
                    session.available_seats -= 1
                    session.save()
                    created_tickets.append(ticket)
    
    return created_tickets


def main():
    """Función principal para crear todos los datos de ejemplo"""
    print("🎬 Creando datos de ejemplo para Cinema Management System...")
    print("=" * 60)
    
    try:
        # Crear películas
        print("\n🎭 Creando películas...")
        movies = create_sample_movies()
        
        # Crear salas
        print("\n🏛️ Creando salas de cine...")
        halls = create_sample_halls()
        
        # Crear sesiones
        print("\n📅 Creando sesiones...")
        sessions = create_sample_sessions()
        
        # Crear entradas de ejemplo
        print("\n🎫 Creando entradas de ejemplo...")
        tickets = create_sample_tickets()
        
        print("\n" + "=" * 60)
        print("✅ ¡Datos de ejemplo creados exitosamente!")
        print(f"📊 Resumen:")
        print(f"   🎭 Películas: {len(movies)}")
        print(f"   🏛️ Salas: {len(halls)}")
        print(f"   📅 Sesiones: {len(sessions)}")
        print(f"   🎫 Entradas: {len(tickets)}")
        print("\n🌐 Puedes ver todo en el admin: http://localhost:8001/admin")
        
    except Exception as e:
        print(f"❌ Error al crear datos de ejemplo: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
