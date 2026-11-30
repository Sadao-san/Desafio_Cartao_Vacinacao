from datetime import date
from typing import Any

from django.utils import timezone
from rest_framework import serializers

from usuario.serializers import UsuarioSerializer
from vacinacao.models import Dose, Vacinacao

PRE_REQUISITO_DOSE: dict[Dose, Dose] = {
    Dose.SEGUNDA_DOSE: Dose.PRIMEIRA_DOSE,
    Dose.TERCEIRA_DOSE: Dose.SEGUNDA_DOSE,
    Dose.PRIMEIRO_REFORCO: Dose.PRIMEIRA_DOSE,
    Dose.SEGUNDO_REFORCO: Dose.PRIMEIRO_REFORCO,
}

class VacinacaoSerializer(serializers.ModelSerializer):
    vacina_nome = serializers.CharField(source='vacina.nome', read_only=True)
    dose_display = serializers.SerializerMethodField()

    class Meta:
        model = Vacinacao
        fields = (
            'id',
            'usuario',
            'vacina',
            'vacina_nome',
            'data_aplicacao',
            'dose',
            'dose_display',
        )
        read_only_fields = ('id',)
        validators = ()

    def validate(self, attrs: dict[str, Any]) -> dict[str, Any]:
        # instance para evitar confusao de type
        instance = self.instance if isinstance(self.instance, Vacinacao) else None

        usuario = attrs.get('usuario', instance.usuario if instance else None)
        vacina = attrs.get('vacina', instance.vacina if instance else None)
        dose = attrs.get('dose', instance.dose if instance else None)

        if usuario is None or vacina is None or dose is None:
            return attrs

        qs = Vacinacao.objects.filter(usuario=usuario, vacina=vacina)
        if instance is not None:
            qs = qs.exclude(pk=instance.pk)

        doses_existentes: set[str] = set(qs.values_list('dose', flat=True))
        dose_enum = Dose(dose)

        # Impede dose duplicada
        if dose_enum in doses_existentes:
            raise serializers.ValidationError(
                {'dose': 'Esta dose já foi registrada para este usuário e vacina.'}
            )

        # Impede conflito com Dose Única
        if Dose.DOSE_UNICA in doses_existentes:
            raise serializers.ValidationError(
                {'dose': 'Esta vacina já possui Dose Única registrada para este usuário.'}
            )
        if dose_enum == Dose.DOSE_UNICA and doses_existentes:
            raise serializers.ValidationError(
                {'dose': 'Não é possível registrar Dose Única quando já existem outras doses.'}
            )

        # Exige ordem sequencial das doses
        pre_requisito = PRE_REQUISITO_DOSE.get(dose_enum)
        if pre_requisito is not None and pre_requisito not in doses_existentes:
            raise serializers.ValidationError(
                {
                    'dose': (
                        f'Para registrar {dose_enum.label}, é necessário '
                        f'registrar {pre_requisito.label} primeiro.'
                    )
                }
            )

        return attrs

    def get_dose_display(self, obj: Vacinacao) -> str:
        return str(Dose(obj.dose).label)

    def validate_data_aplicacao(self, value) -> date:
        # Verificar se a data de aplicação está a frente da data de hoje
        if value > timezone.localdate():
            raise serializers.ValidationError(
                'A data de aplicação não pode ser depois da data de hoje.'
                )
        return value

class CartaoVacinacaoSerializer(serializers.Serializer):
    usuario = UsuarioSerializer(read_only=True)
    vacinacoes = VacinacaoSerializer(many=True, read_only=True)