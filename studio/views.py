from django.shortcuts import render
from django.http import JsonResponse
from .models import FashionItem
from django.core.serializers import serialize
import json

def fashion_studio_view(request):
    """
    Renderiza a página principal do Fashion Studio.
    Passa todos os itens de moda para o frontend.
    """
    # Para simplificar, pegamos todos os itens e serializamos para JSON
    items = FashionItem.objects.all()
    
    # Serializa os itens para o formato JSON que o JS pode consumir
    # 'fields' especifica quais campos incluir
    items_json = serialize('json', items, fields=('id', 'name', 'category', 'color', 'price', 'image_url', 'style', 'description'))
    
    # Precisamos processar o JSON serializado pelo Django para que fique limpo
    # e acessível pelo JavaScript
    items_list = json.loads(items_json)
    
    # Limpando o formato do Django para um formato JS amigável
    clean_items = []
    for item in items_list:
        clean_items.append({
            'id': f"item_{item['pk']}", # Recriando o ID no formato 'item_X'
            **item['fields']
        })

    context = {
        'initial_items_json': json.dumps(clean_items)
    }

    return render(request, 'studio/index.html', context)

# --- Exemplo de endpoint (API) para salvar dados no futuro ---
# Nota: Para um aplicativo robusto, usaríamos um framework REST como Django Rest Framework (DRF).
def update_wardrobe(request):
    """Endpoint de API simples para receber dados do guarda-roupa."""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            # Aqui você processaria a lógica de salvar/remover no banco de dados Django.
            # Ex: FashionItem.objects.filter(pk=data['item_id']).update(is_in_wardrobe=data['action'])
            return JsonResponse({'status': 'success', 'message': 'Guarda-roupa atualizado.'})
        except json.JSONDecodeError:
            return JsonResponse({'status': 'error', 'message': 'JSON inválido.'}, status=400)
    return JsonResponse({'status': 'error', 'message': 'Método não permitido.'}, status=405)