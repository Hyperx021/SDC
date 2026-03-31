from django.contrib import admin
from .models import Carona

@admin.register(Carona)
class CaronaAdmin(admin.ModelAdmin):
    list_display = ('motorista', 'origem', 'destino', 'data_saida', 'vagas_disponiveis')
    

    list_filter = ('data_saida', 'origem', 'destino')
    

    search_fields = ('origem', 'destino', 'motorista__username')