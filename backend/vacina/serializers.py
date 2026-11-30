from rest_framework import serializers

from vacina.models import Vacina


class VacinaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vacina
        fields = ('id', 'nome')
        read_only_fields = ('id',)
