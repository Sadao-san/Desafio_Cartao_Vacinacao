import uuid

import pytest
from django.utils import timezone
from rest_framework import status

from conftest import TypedAPIClient
from usuario.models import Usuario
from vacina.models import Vacina
from vacinacao.models import Dose, Vacinacao

pytestmark = pytest.mark.django_db

def test_cadastrar_usuario_com_sucesso(api_client: TypedAPIClient) -> None:
    payload = {'nome': 'Maria Silva', 'numero_identificacao': '12345678900'}

    response = api_client.post('/api/usuarios/', payload, format='json')

    assert response.status_code == status.HTTP_201_CREATED
    assert response.json()['nome'] == 'Maria Silva'
    assert response.json()['numero_identificacao'] == '12345678900'


def test_nao_permite_numero_identificacao_duplicado(api_client: TypedAPIClient) -> None:
    Usuario.objects.create(nome='Maria', numero_identificacao='12345678900')

    response = api_client.post(
        '/api/usuarios/',
        {'nome': 'João', 'numero_identificacao': '12345678900'},
        format='json',
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert 'numero_identificacao' in response.json()


def test_consultar_cartao_vacinacao_do_usuario(api_client: TypedAPIClient) -> None:
    usuario = Usuario.objects.create(nome='Maria', numero_identificacao='11122233344')
    vacina = Vacina.objects.create(nome='BCG')
    hoje = timezone.localdate()
    Vacinacao.objects.create(
        usuario=usuario,
        vacina=vacina,
        data_aplicacao=hoje,
        dose=Dose.PRIMEIRA_DOSE,
    )

    response = api_client.get(f'/api/usuarios/{usuario.id}/cartao/')

    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data['usuario']['id'] == str(usuario.id)
    assert len(data['vacinacoes']) == 1
    assert data['vacinacoes'][0]['vacina_nome'] == 'BCG'
    assert data['vacinacoes'][0]['dose'] == Dose.PRIMEIRA_DOSE
    assert data['vacinacoes'][0]['dose_display'] == '1ª Dose'
    assert data['vacinacoes'][0]['data_aplicacao'] == hoje.isoformat()


def test_consultar_cartao_de_usuario_inexistente_retorna_404(api_client: TypedAPIClient) -> None:
    response = api_client.get(f'/api/usuarios/{uuid.uuid4()}/cartao/')

    assert response.status_code == status.HTTP_404_NOT_FOUND


def test_remover_usuario_exclui_vacinacoes_em_cascata(api_client: TypedAPIClient) -> None:
    usuario = Usuario.objects.create(nome='Carlos', numero_identificacao='99988877766')
    vacina = Vacina.objects.create(nome='Hepatite B')
    Vacinacao.objects.create(
        usuario=usuario,
        vacina=vacina,
        data_aplicacao=timezone.localdate(),
        dose=Dose.PRIMEIRA_DOSE,
    )

    response = api_client.delete(f'/api/usuarios/{usuario.id}/')

    assert response.status_code == status.HTTP_204_NO_CONTENT
    assert Usuario.objects.count() == 0
    # Confirma que os registros de vacinação sumiram em cascata
    assert Vacinacao.objects.count() == 0
    # Confirma que a vacina cadastrada no sistema NÃO foi apagada
    assert Vacina.objects.count() == 1
