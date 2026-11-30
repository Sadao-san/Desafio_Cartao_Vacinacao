from django.contrib import admin

from .models import Usuario


@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = (
        'nome',
        'numero_identificacao',
    )
    list_filter = (
        'nome',
        'numero_identificacao',
    )
    search_fields = (
        'nome',
        'numero_identificacao',
    )
