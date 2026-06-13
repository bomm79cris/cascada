from django.contrib import admin
from .models import Cliente, Proceso

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre_empresa', 'nit')
    search_fields = ('nombre_empresa', 'nit')

@admin.register(Proceso)
class ProcesoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre_proceso', 'cliente', 'usuario', 'fecha_actualizacion')
    list_filter = ('cliente', 'fecha_creacion')
    search_fields = ('nombre_proceso', 'autor')
