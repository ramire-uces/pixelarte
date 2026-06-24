from django.contrib import admin

from .models import Consulta, UsuarioPermitido


@admin.register(Consulta)
class ConsultaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'email', 'asunto', 'categoria', 'fecha_creacion')
    list_filter = ('categoria', 'fecha_creacion')
    search_fields = ('nombre', 'email', 'asunto', 'mensaje')
    readonly_fields = ('categoria', 'fecha_creacion', 'fecha_actualizacion')


@admin.register(UsuarioPermitido)
class UsuarioPermitidoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'email', 'codigo_validacion')
    search_fields = ('nombre', 'email')
