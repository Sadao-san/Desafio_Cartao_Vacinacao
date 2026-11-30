from datetime import timedelta

import pytest
from django.utils import timezone
from rest_framework import status

from conftest import TypedAPIClient
from usuario.models import Usuario
from vacina.models import Vacina
from vacinacao.models import Dose, Vacinacao

pytestmark = pytest.mark.django_db


@pytest.fixture
def usuario() -> Usuario:
    return Usuario.objects.create(nome='Ana Souza', numero_identificacao='55566677788')


@pytest.fixture
def vacina() -> Vacina:
    return Vacina.objects.create(nome='COVID-19')


def test_registrar_sequencia_completa_de_doses(
    api_client: TypedAPIClient,
    usuario: Usuario,
    vacina: Vacina,
) -> None:
    hoje = timezone.localdate().isoformat()
    doses_em_ordem = [
        Dose.PRIMEIRA_DOSE,
        Dose.SEGUNDA_DOSE,
        Dose.TERCEIRA_DOSE,
        Dose.PRIMEIRO_REFORCO,
        Dose.SEGUNDO_REFORCO,
    ]

    for dose in doses_em_ordem:
        response = api_client.post(
            '/api/vacinacoes/',
            {
                'usuario': str(usuario.id),
                'vacina': str(vacina.id),
                'data_aplicacao': hoje,
                'dose': dose,
            },
            format='json',
        )
        assert response.status_code == status.HTTP_201_CREATED

    assert Vacinacao.objects.filter(usuario=usuario, vacina=vacina).count() == 5


def test_bloqueia_segunda_dose_sem_primeira_dose(
    api_client: TypedAPIClient,
    usuario: Usuario,
    vacina: Vacina,
) -> None:
    response = api_client.post(
        '/api/vacinacoes/',
        {
            'usuario': str(usuario.id),
            'vacina': str(vacina.id),
            'data_aplicacao': timezone.localdate().isoformat(),
            'dose': Dose.SEGUNDA_DOSE,
        },
        format='json',
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert 'dose' in response.json()


def test_bloqueia_dose_duplicada(
    api_client: TypedAPIClient,
    usuario: Usuario,
    vacina: Vacina,
) -> None:
    hoje = timezone.localdate()
    Vacinacao.objects.create(
        usuario=usuario,
        vacina=vacina,
        data_aplicacao=hoje,
        dose=Dose.PRIMEIRA_DOSE,
    )

    response = api_client.post(
        '/api/vacinacoes/',
        {
            'usuario': str(usuario.id),
            'vacina': str(vacina.id),
            'data_aplicacao': hoje.isoformat(),
            'dose': Dose.PRIMEIRA_DOSE,
        },
        format='json',
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert 'dose' in response.json()


def test_bloqueia_conflito_com_dose_unica(
    api_client: TypedAPIClient,
    usuario: Usuario,
    vacina: Vacina,
) -> None:
    hoje = timezone.localdate()
    Vacinacao.objects.create(
        usuario=usuario,
        vacina=vacina,
        data_aplicacao=hoje,
        dose=Dose.DOSE_UNICA,
    )

    response = api_client.post(
        '/api/vacinacoes/',
        {
            'usuario': str(usuario.id),
            'vacina': str(vacina.id),
            'data_aplicacao': hoje.isoformat(),
            'dose': Dose.PRIMEIRA_DOSE,
        },
        format='json',
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert 'dose' in response.json()


def test_bloqueia_dose_unica_quando_ja_existem_outras_doses(
    api_client: TypedAPIClient,
    usuario: Usuario,
    vacina: Vacina,
) -> None:
    hoje = timezone.localdate()
    Vacinacao.objects.create(
        usuario=usuario,
        vacina=vacina,
        data_aplicacao=hoje,
        dose=Dose.PRIMEIRA_DOSE,
    )

    response = api_client.post(
        '/api/vacinacoes/',
        {
            'usuario': str(usuario.id),
            'vacina': str(vacina.id),
            'data_aplicacao': hoje.isoformat(),
            'dose': Dose.DOSE_UNICA,
        },
        format='json',
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert 'dose' in response.json()


def test_bloqueia_dose_invalida(
    api_client: TypedAPIClient,
    usuario: Usuario,
    vacina: Vacina,
) -> None:
    response = api_client.post(
        '/api/vacinacoes/',
        {
            'usuario': str(usuario.id),
            'vacina': str(vacina.id),
            'data_aplicacao': timezone.localdate().isoformat(),
            'dose': '99_DOSE',
        },
        format='json',
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert 'dose' in response.json()


def test_bloqueia_data_aplicacao_futura(
    api_client: TypedAPIClient,
    usuario: Usuario,
    vacina: Vacina,
) -> None:
    amanha = (timezone.localdate() + timedelta(days=1)).isoformat()

    response = api_client.post(
        '/api/vacinacoes/',
        {
            'usuario': str(usuario.id),
            'vacina': str(vacina.id),
            'data_aplicacao': amanha,
            'dose': Dose.PRIMEIRA_DOSE,
        },
        format='json',
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert 'data_aplicacao' in response.json()


def test_excluir_registro_especifico_de_vacinacao(
    api_client: TypedAPIClient,
    usuario: Usuario,
    vacina: Vacina,
) -> None:
    vacinacao = Vacinacao.objects.create(
        usuario=usuario,
        vacina=vacina,
        data_aplicacao=timezone.localdate(),
        dose=Dose.PRIMEIRA_DOSE,
    )

    response = api_client.delete(f'/api/vacinacoes/{vacinacao.id}/')

    assert response.status_code == status.HTTP_204_NO_CONTENT
    assert Vacinacao.objects.count() == 0
    assert Usuario.objects.count() == 1
    assert Vacina.objects.count() == 1
