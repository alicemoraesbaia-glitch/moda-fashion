from django.db import models

class FashionItem(models.Model):
    """Representa um item de moda no banco de dados."""
    name = models.CharField(max_length=100, verbose_name="Nome do Item")
    category = models.CharField(max_length=50, verbose_name="Categoria")
    color = models.CharField(max_length=30, verbose_name="Cor")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Preço")
    image_url = models.URLField(default="https://placehold.co/100x150/1f2937/ffffff?text=MODA", verbose_name="URL da Imagem")
    style = models.CharField(max_length=50, default="Casual", verbose_name="Estilo")
    description = models.TextField(verbose_name="Descrição Detalhada", blank=True)
    
    # Campo para simular a adição ao guarda-roupa (será manipulado no frontend, mas útil para o admin)
    is_in_wardrobe = models.BooleanField(default=False, verbose_name="No Guarda-Roupa (Admin)")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Item de Moda"
        verbose_name_plural = "Itens de Moda"