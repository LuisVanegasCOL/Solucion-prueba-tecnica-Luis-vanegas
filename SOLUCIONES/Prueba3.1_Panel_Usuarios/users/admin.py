from django.contrib import admin
from .models import User, Preference


class PreferenceInline(admin.TabularInline):
    """Inline para gestionar preferencias dentro del usuario"""
    model = Preference
    extra = 1
    fields = ['value']


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    """Administración de usuarios en Django Admin"""
    list_display = ['name', 'email', 'affiliate', 'get_preferences_count', 'created_at']
    list_filter = ['affiliate', 'created_at']
    search_fields = ['name', 'email']
    readonly_fields = ['created_at', 'updated_at']
    inlines = [PreferenceInline]
    
    fieldsets = (
        ('Información básica', {
            'fields': ('name', 'email', 'affiliate')
        }),
        ('Fechas', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def get_preferences_count(self, obj):
        """Mostrar cantidad de preferencias"""
        return obj.preferences.count()
    get_preferences_count.short_description = 'Preferencias'


@admin.register(Preference)
class PreferenceAdmin(admin.ModelAdmin):
    """Administración de preferencias en Django Admin"""
    list_display = ['user', 'value', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__name', 'user__email', 'value']
    readonly_fields = ['created_at']
    
    def get_queryset(self, request):
        """Optimizar consultas con select_related"""
        return super().get_queryset(request).select_related('user')