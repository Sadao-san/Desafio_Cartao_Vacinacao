from rest_framework import viewsets

from vacina.models import Vacina
from vacina.serializers import VacinaSerializer


class VacinaViewSet(viewsets.ModelViewSet):
    queryset = Vacina.objects.all().order_by('nome')
    serializer_class = VacinaSerializer