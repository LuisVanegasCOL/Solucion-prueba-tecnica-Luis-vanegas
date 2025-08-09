from django.contrib import admin
from .models import Movie, CinemaHall, MovieSession, Seat, Ticket


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ['title', 'genre', 'duration_minutes', 'rating', 'release_date', 'is_active']
    list_filter = ['genre', 'rating', 'is_active', 'release_date']
    search_fields = ['title', 'director', 'genre']
    list_editable = ['is_active']
    ordering = ['-release_date']
    date_hierarchy = 'release_date'
    
    fieldsets = (
        ('Información básica', {
            'fields': ('title', 'description', 'genre', 'director')
        }),
        ('Detalles técnicos', {
            'fields': ('duration_minutes', 'rating', 'release_date')
        }),
        ('Multimedia', {
            'fields': ('poster_url', 'trailer_url'),
            'classes': ('collapse',)
        }),
        ('Estado', {
            'fields': ('is_active',)
        }),
    )


@admin.register(CinemaHall)
class CinemaHallAdmin(admin.ModelAdmin):
    list_display = ['name', 'total_seats', 'rows', 'seats_per_row', 'is_active']
    list_filter = ['is_active']
    search_fields = ['name']
    list_editable = ['is_active']
    ordering = ['name']
    
    readonly_fields = ['total_seats']
    
    def save_model(self, request, obj, form, change):
        # El método save del modelo calculará automáticamente total_seats
        obj.save()


class SeatInline(admin.TabularInline):
    model = Seat
    extra = 0
    fields = ['row', 'number', 'is_available']
    ordering = ['row', 'number']


@admin.register(MovieSession)
class MovieSessionAdmin(admin.ModelAdmin):
    list_display = ['movie', 'cinema_hall', 'date', 'time', 'price', 'available_seats', 'sold_seats', 'is_active']
    list_filter = ['date', 'cinema_hall', 'is_active', 'movie__genre']
    search_fields = ['movie__title', 'cinema_hall__name']
    list_editable = ['price', 'is_active']
    ordering = ['-date', 'time']
    date_hierarchy = 'date'
    
    fieldsets = (
        ('Programación', {
            'fields': ('movie', 'cinema_hall', 'date', 'time')
        }),
        ('Precios y disponibilidad', {
            'fields': ('price', 'available_seats')
        }),
        ('Estado', {
            'fields': ('is_active',)
        }),
    )
    
    readonly_fields = []
    
    def sold_seats(self, obj):
        return obj.sold_seats
    sold_seats.short_description = 'Vendidos'
    
    def save_model(self, request, obj, form, change):
        # Si es una nueva sesión, inicializar available_seats
        if not change:
            obj.available_seats = obj.cinema_hall.total_seats
        obj.save()


@admin.register(Seat)
class SeatAdmin(admin.ModelAdmin):
    list_display = ['cinema_hall', 'row', 'number', 'seat_name', 'is_available']
    list_filter = ['cinema_hall', 'row', 'is_available']
    search_fields = ['cinema_hall__name', 'row']
    list_editable = ['is_available']
    ordering = ['cinema_hall', 'row', 'number']
    
    def seat_name(self, obj):
        return f"{obj.row}{obj.number}"
    seat_name.short_description = 'Asiento'


class TicketInline(admin.TabularInline):
    model = Ticket
    extra = 0
    fields = ['seat', 'customer_name', 'customer_email', 'total_price', 'status']
    readonly_fields = ['booking_reference', 'purchase_date', 'total_price']


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ['booking_reference', 'customer_name', 'session', 'seat', 'total_price', 'status', 'purchase_date']
    list_filter = ['status', 'purchase_date', 'session__date', 'session__movie']
    search_fields = ['booking_reference', 'customer_name', 'customer_email']
    list_editable = ['status']
    ordering = ['-purchase_date']
    date_hierarchy = 'purchase_date'
    
    fieldsets = (
        ('Información de la reserva', {
            'fields': ('booking_reference', 'session', 'seat')
        }),
        ('Datos del cliente', {
            'fields': ('customer_name', 'customer_email')
        }),
        ('Pago y estado', {
            'fields': ('total_price', 'status')
        }),
        ('Fechas', {
            'fields': ('purchase_date',),
            'classes': ('collapse',)
        }),
    )
    
    readonly_fields = ['booking_reference', 'purchase_date', 'total_price']
    
    def save_model(self, request, obj, form, change):
        if not change:
            # Generar referencia automáticamente para nuevas entradas
            import uuid
            obj.booking_reference = str(uuid.uuid4())[:8].upper()
            obj.total_price = obj.session.price
        obj.save()


# Personalización del sitio de administración
admin.site.site_header = "Cinema Management System"
admin.site.site_title = "Cinema Admin"
admin.site.index_title = "Panel de Administración del Cine"