from django.contrib import admin
from .models import FashionItem

@admin.register(FashionItem)
class FashionItemAdmin(admin.ModelAdmin):
    """Configuração para o modelo FashionItem no painel de administração."""
    list_display = ('name', 'category', 'price', 'is_in_wardrobe')
    list_filter = ('category', 'color', 'is_in_wardrobe')
    search_fields = ('name', 'description')
    ordering = ('name',)