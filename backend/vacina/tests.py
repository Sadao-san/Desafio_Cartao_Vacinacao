import pytest
from rest_framework import status

from conftest import TypedAPIClient
from vacina.models import Vacina

pytestmark = pytest.mark.django_db

def test_cadastrar_vacina_com_sucesso(api_client: TypedAPIClient) -> None:
    response = api_client.post('/api/vacinas/', {'nome': 'BCG'}, format='json')

    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data['nome'] == 'BCG'
    assert 'id' in data
    assert Vacina.objects.count() == 1


def test_nao_permite_vacina_com_nome_duplicado(api_client: TypedAPIClient) -> None:
    Vacina.objects.create(nome='BCG')

    response = api_client.post('/api/vacinas/', {'nome': 'BCG'}, format='json')

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert 'nome' in response.json()


def test_listar_e_atualizar_vacina(api_client: TypedAPIClient) -> None:
    vacina = Vacina.objects.create(nome='Covid')

    list_response = api_client.get('/api/vacinas/')
    assert list_response.status_code == status.HTTP_200_OK
    assert len(list_response.json()) == 1

    patch_response = api_client.patch(
        f'/api/vacinas/{vacina.id}/',
        {'nome': 'COVID-19'},
        format='json',
    )
    assert patch_response.status_code == status.HTTP_200_OK
    assert patch_response.json()['nome'] == 'COVID-19'


def test_excluir_vacina(api_client: TypedAPIClient) -> None:
    vacina = Vacina.objects.create(nome='Febre Amarela')

    response = api_client.delete(f'/api/vacinas/{vacina.id}/')

    assert response.status_code == status.HTTP_204_NO_CONTENT
    assert Vacina.objects.count() == 0