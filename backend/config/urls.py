from django.contrib import admin
from django.urls import path, include # O include é essencial aqui

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Esta linha conecta o projeto global ao arquivo urls.py do seu app
    path('', include('caronas.urls')), 
]