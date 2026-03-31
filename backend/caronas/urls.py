from django.urls import path
from . import views

urlpatterns = [
    path('api/caronas/', views.api_listar_caronas, name='api_listar_caronas'),
    
    
    path('api/caronas/disponiveis/', views.api_caronas_disponiveis, name='api_caronas_disponiveis'),
]