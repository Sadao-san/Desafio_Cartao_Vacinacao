import uuid

from django.db import models

from usuario.models import Usuario
from vacina.models import Vacina


class Dose(models.TextChoices):
    PRIMEIRA_DOSE = '1_DOSE', '1ª Dose'
    SEGUNDA_DOSE = '2_DOSE', '2ª Dose'
    TERCEIRA_DOSE = '3_DOSE', '3ª Dose'
    PRIMEIRO_REFORCO = '1_REFORCO', '1º Reforço'
    SEGUNDO_REFORCO = '2_REFORCO', '2º Reforço'
    DOSE_UNICA = 'DOSE_UNICA', 'Dose Única'


class Vacinacao(models.Model):
    id =  models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='vacinacoes')
    vacina = models.ForeignKey(Vacina, on_delete=models.CASCADE, related_name='vacinacoes')
    data_aplicacao = models.DateField()
    dose = models.CharField(max_length=20, choices=Dose.choices)

    class Meta:
        verbose_name = 'Vacinação'
        verbose_name_plural = 'Vacinações'
        constraints = (
            models.UniqueConstraint(
                fields=['usuario', 'vacina', 'dose'],
                name='unique_usuario_vacina_dose',
            ),
        )
        ordering = ('data_aplicacao',)

    def __str__(self):
        return f'{self.usuario.nome} - {self.vacina.nome} ({Dose(self.dose).label})'