from django.db import models


class User(models.Model):
    """
    Modelo de Usuario para la aplicación de panel de usuarios.
    Almacena información básica del usuario incluyendo afiliación.
    """
    name = models.CharField(max_length=100, verbose_name="Nombre")
    email = models.EmailField(unique=True, verbose_name="Correo electrónico")
    affiliate = models.BooleanField(default=False, verbose_name="Afiliado")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de creación")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Última actualización")

    class Meta:
        verbose_name = "Usuario"
        verbose_name_plural = "Usuarios"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} ({self.email})"

    @property
    def preferences_list(self):
        """Retorna lista de preferencias como strings para serialización"""
        return [pref.value for pref in self.preferences.all()]


class Preference(models.Model):
    """
    Modelo de Preferencia vinculado a un Usuario.
    Permite múltiples preferencias por usuario en tabla separada.
    """
    user = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='preferences',
        verbose_name="Usuario"
    )
    value = models.CharField(max_length=50, verbose_name="Valor de preferencia")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de creación")

    class Meta:
        verbose_name = "Preferencia"
        verbose_name_plural = "Preferencias"
        unique_together = ['user', 'value']  # Evita preferencias duplicadas por usuario
        ordering = ['value']

    def __str__(self):
        return f"{self.user.name} - {self.value}"