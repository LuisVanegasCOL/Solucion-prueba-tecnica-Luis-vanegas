from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Movie(models.Model):
    """
    Modelo para representar películas en cartelera
    """
    title = models.CharField(max_length=200, verbose_name="Título")
    description = models.TextField(verbose_name="Descripción")
    duration_minutes = models.PositiveIntegerField(
        validators=[MinValueValidator(1)],
        verbose_name="Duración (minutos)"
    )
    genre = models.CharField(max_length=100, verbose_name="Género")
    director = models.CharField(max_length=150, verbose_name="Director")
    rating = models.CharField(
        max_length=10,
        choices=[
            ('G', 'General'),
            ('PG', 'Parental Guidance'),
            ('PG-13', 'PG-13'),
            ('R', 'Restricted'),
            ('NC-17', 'Adults Only'),
        ],
        default='PG',
        verbose_name="Clasificación"
    )
    release_date = models.DateField(verbose_name="Fecha de estreno")
    poster_url = models.URLField(
        blank=True, 
        null=True, 
        verbose_name="URL del póster"
    )
    trailer_url = models.URLField(
        blank=True, 
        null=True, 
        verbose_name="URL del tráiler"
    )
    is_active = models.BooleanField(default=True, verbose_name="Activa en cartelera")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['title']
        verbose_name = "Película"
        verbose_name_plural = "Películas"

    def __str__(self):
        return f"{self.title} ({self.duration_minutes}min)"


class CinemaHall(models.Model):
    """
    Modelo para representar salas de cine
    """
    name = models.CharField(max_length=50, verbose_name="Nombre de la sala")
    total_seats = models.PositiveIntegerField(
        validators=[MinValueValidator(1)],
        verbose_name="Total de asientos"
    )
    rows = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(26)],
        default=10,
        verbose_name="Número de filas"
    )
    seats_per_row = models.PositiveIntegerField(
        validators=[MinValueValidator(1)],
        default=10,
        verbose_name="Asientos por fila"
    )
    is_active = models.BooleanField(default=True, verbose_name="Sala activa")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']
        verbose_name = "Sala de cine"
        verbose_name_plural = "Salas de cine"

    def __str__(self):
        return f"{self.name} ({self.total_seats} asientos)"

    def save(self, *args, **kwargs):
        # Calcular total_seats automáticamente
        self.total_seats = self.rows * self.seats_per_row
        super().save(*args, **kwargs)


class MovieSession(models.Model):
    """
    Modelo para representar sesiones/funciones de películas
    """
    movie = models.ForeignKey(
        Movie, 
        on_delete=models.CASCADE, 
        related_name='sessions',
        verbose_name="Película"
    )
    cinema_hall = models.ForeignKey(
        CinemaHall, 
        on_delete=models.CASCADE, 
        related_name='sessions',
        verbose_name="Sala"
    )
    date = models.DateField(verbose_name="Fecha")
    time = models.TimeField(verbose_name="Hora")
    price = models.DecimalField(
        max_digits=8, 
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name="Precio por entrada"
    )
    available_seats = models.PositiveIntegerField(
        verbose_name="Asientos disponibles"
    )
    is_active = models.BooleanField(default=True, verbose_name="Sesión activa")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['date', 'time']
        verbose_name = "Sesión"
        verbose_name_plural = "Sesiones"
        unique_together = ['cinema_hall', 'date', 'time']

    def __str__(self):
        return f"{self.movie.title} - {self.date} {self.time} - {self.cinema_hall.name}"

    def save(self, *args, **kwargs):
        # Inicializar available_seats con el total de la sala si es una nueva sesión
        if not self.pk:
            self.available_seats = self.cinema_hall.total_seats
        super().save(*args, **kwargs)

    @property
    def sold_seats(self):
        return self.cinema_hall.total_seats - self.available_seats

    @property
    def is_sold_out(self):
        return self.available_seats == 0


class Seat(models.Model):
    """
    Modelo para representar asientos individuales en una sala
    """
    cinema_hall = models.ForeignKey(
        CinemaHall,
        on_delete=models.CASCADE,
        related_name='seats',
        verbose_name="Sala"
    )
    row = models.CharField(max_length=2, verbose_name="Fila")  # A, B, C, etc.
    number = models.PositiveIntegerField(verbose_name="Número")
    is_available = models.BooleanField(default=True, verbose_name="Disponible")

    class Meta:
        ordering = ['row', 'number']
        verbose_name = "Asiento"
        verbose_name_plural = "Asientos"
        unique_together = ['cinema_hall', 'row', 'number']

    def __str__(self):
        return f"{self.cinema_hall.name} - {self.row}{self.number}"


class Ticket(models.Model):
    """
    Modelo para representar entradas compradas
    """
    session = models.ForeignKey(
        MovieSession,
        on_delete=models.CASCADE,
        related_name='tickets',
        verbose_name="Sesión"
    )
    seat = models.ForeignKey(
        Seat,
        on_delete=models.CASCADE,
        related_name='tickets',
        verbose_name="Asiento"
    )
    customer_name = models.CharField(max_length=150, verbose_name="Nombre del cliente")
    customer_email = models.EmailField(verbose_name="Email del cliente")
    purchase_date = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de compra")
    total_price = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        verbose_name="Precio total"
    )
    status = models.CharField(
        max_length=20,
        choices=[
            ('PENDING', 'Pendiente'),
            ('CONFIRMED', 'Confirmado'),
            ('CANCELLED', 'Cancelado'),
        ],
        default='CONFIRMED',
        verbose_name="Estado"
    )
    booking_reference = models.CharField(
        max_length=20,
        unique=True,
        verbose_name="Referencia de reserva"
    )

    class Meta:
        ordering = ['-purchase_date']
        verbose_name = "Entrada"
        verbose_name_plural = "Entradas"
        unique_together = ['session', 'seat']

    def __str__(self):
        return f"{self.booking_reference} - {self.customer_name}"

    def save(self, *args, **kwargs):
        if not self.pk:
            # Generar referencia de reserva automáticamente
            import uuid
            self.booking_reference = str(uuid.uuid4())[:8].upper()
            # Establecer precio total basado en la sesión
            self.total_price = self.session.price
        super().save(*args, **kwargs)