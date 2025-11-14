from django.urls import path
from . import views

urlpatterns = [
    # Mapeia a URL raiz do app para a view principal
    path('', views.fashion_studio_view, name='fashion_studio_home'),
    # Mapeia um endpoint de API para futuras interações (exemplo)
    path('api/wardrobe/update/', views.update_wardrobe, name='update_wardrobe'),
]