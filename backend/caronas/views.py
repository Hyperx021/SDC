from django.http import JsonResponse
from .models import Carona

def api_listar_caronas(request):
    caronas = Carona.objects.all() 
    dados = []
    
    for c in caronas:
        dados.append({
            "id": c.id,
            "motorista": c.motorista.username,
            "origem": c.origem,
            "destino": c.destino,
            "vagas": c.vagas_disponiveis,
            "data": c.data_saida.strftime('%d/%m/%Y %H:%M'),
            "valor": str(c.valor_contribuicao)
        })
    
    return JsonResponse(dados, safe=False)


def api_caronas_disponiveis(request):
    caronas_filtradas = Carona.objects.filter(vagas_disponiveis__gt=0)
    
    dados = []
    for c in caronas_filtradas:
        dados.append({
            "id": c.id,
            "origem": c.origem,
            "destino": c.destino,
            "vagas": c.vagas_disponiveis
        })
        
    return JsonResponse(dados, safe=False)