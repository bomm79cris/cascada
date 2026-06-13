from django.db import models
from django.contrib.auth.models import User

class Cliente(models.Model):
    nombre_empresa = models.CharField(max_length=255)
    nit = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.nombre_empresa

class Proceso(models.Model):
    nombre_proceso = models.CharField(max_length=255)
    proposito_resumen = models.TextField(blank=True, null=True)
    autor = models.CharField(max_length=150, blank=True, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    estructura_iso24774 = models.JSONField(help_text="Guarda el árbol completo JSON según ISO 24774")
    
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='procesos')
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='procesos')

    def __str__(self):
        return f"{self.nombre_proceso} ({self.cliente.nombre_empresa})"
