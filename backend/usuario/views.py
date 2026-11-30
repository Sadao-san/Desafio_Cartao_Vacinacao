from drf_spectacular.utils import extend_schema
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from usuario.models import Usuario
from usuario.serializers import UsuarioSerializer
from vacinacao.serializers import CartaoVacinacaoSerializer


class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = Usuario.objects.all().order_by('nome')
    serializer_class = UsuarioSerializer

    @extend_schema(responses=CartaoVacinacaoSerializer)
    @action(detail=True, methods=['get'], url_path='cartao')
    def cartao(self, request, pk=None):
        usuario = self.get_object()
        vacinacoes = usuario.vacinacoes.select_related('vacina').all()
        serializer = CartaoVacinacaoSerializer({
            'usuario': usuario,
            'vacinacoes': vacinacoes,
        })

        return Response(serializer.data)
    