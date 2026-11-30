import uuid

from django.db import models


class Usuario(models.Model):
    id =  models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nome = models.CharField(max_length=100)
    numero_identificacao = models.CharField(max_length=30, unique=True)

    class Meta:
        verbose_name = 'Usuário'
        verbose_name_plural = 'Usuários'

    def __str__(self):
        return f'{self.nome} - ({self.numero_identificacao})'