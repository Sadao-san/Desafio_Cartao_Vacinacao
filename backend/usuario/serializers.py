from rest_framework import serializers

from usuario.models import Usuario


class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usuario
        fields = ('id', 'nome', 'numero_identificacao')
        read_only_fields = ('id',)
