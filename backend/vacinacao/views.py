from rest_framework import viewsets

from vacinacao.models import Vacinacao
from vacinacao.serializers import VacinacaoSerializer


class VacinacaoViewSet(viewsets.ModelViewSet):
    queryset = Vacinacao.objects.select_related('usuario', 'vacina').all()
    serializer_class = VacinacaoSerializer
