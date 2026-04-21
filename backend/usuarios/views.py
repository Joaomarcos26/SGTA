from django.http import JsonResponse
from .models import Usuario

def listar_usuarios(request):
    usuarios = Usuario.objects.all()

    data = []
    for u in usuarios:
        data.append({
            'id': u.id,
            'nome': u.nome,
            'email': u.email,
            'ativo': u.ativo,
            'data_criacao': u.data_criacao,
        })

    return JsonResponse(data, safe=False)

from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from .models import Usuario

def buscar_usuario_por_id(request, id):
    usuario = get_object_or_404(Usuario, id=id)

    data = {
        'id': usuario.id,
        'nome': usuario.nome,
        'email': usuario.email,
        'ativo': usuario.ativo,
        'data_criacao': usuario.data_criacao,
    }

    return JsonResponse(data)