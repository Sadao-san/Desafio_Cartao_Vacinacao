from django.contrib import admin

from .models import Vacinacao


@admin.register(Vacinacao)
class VacinacaoAdmin(admin.ModelAdmin):
    list_display = (
        'usuario',
        'vacina',
        'data_aplicacao',
        'dose',
    )
    list_filter = (
        'usuario',
        'vacina',
        'data_aplicacao',
        'dose',
    )
    search_fields = (
        'usuario',
        'vacina',
        'data_aplicacao',
        'dose',
    )