from django.contrib import admin

from .models import Vacina


@admin.register(Vacina)
class VacinaAdmin(admin.ModelAdmin):
    list_display = (
        'nome',
    )
    list_filter = (
        'nome',
    )
    search_fields = (
        'nome',
    )