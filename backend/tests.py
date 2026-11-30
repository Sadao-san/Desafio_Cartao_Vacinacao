import pytest
from django.contrib.auth.models import User
from rest_framework import status

from conftest import TypedAPIClient

pytestmark = pytest.mark.django_db


def test_acesso_sem_token_retorna_401(anon_client: TypedAPIClient) -> None:
    response = anon_client.get('/api/vacinas/')

    assert response.status_code == status.HTTP_401_UNAUTHORIZED


def test_registrar_nova_conta_com_sucesso(anon_client: TypedAPIClient) -> None:
    response = anon_client.post(
        '/api/auth/register/',
        {'username': 'novo_usuario', 'password': 'senha1234'},
        format='json',
    )

    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data['username'] == 'novo_usuario'
    assert 'password' not in data
    assert User.objects.filter(username='novo_usuario').exists()


def test_obter_token_e_acessar_rota_protegida(anon_client: TypedAPIClient) -> None:
    User.objects.create_user(username='maria', password='senha1234')

    token_response = anon_client.post(
        '/api/auth/token/',
        {'username': 'maria', 'password': 'senha1234'},
        format='json',
    )

    assert token_response.status_code == status.HTTP_200_OK
    tokens = token_response.json()
    assert 'access' in tokens
    assert 'refresh' in tokens

    # Usa o token Bearer para acessar uma rota protegida
    anon_client.credentials(HTTP_AUTHORIZATION=f"Bearer {tokens['access']}")
    api_response = anon_client.get('/api/vacinas/')
    assert api_response.status_code == status.HTTP_200_OK


def test_login_com_senha_invalida_retorna_401(anon_client: TypedAPIClient) -> None:
    User.objects.create_user(username='maria', password='senha1234')

    response = anon_client.post(
        '/api/auth/token/',
        {'username': 'maria', 'password': 'senha_errada'},
        format='json',
    )

    assert response.status_code == status.HTTP_401_UNAUTHORIZED


def test_renovar_token_com_refresh(anon_client: TypedAPIClient) -> None:
    User.objects.create_user(username='maria', password='senha1234')
    token_response = anon_client.post(
        '/api/auth/token/',
        {'username': 'maria', 'password': 'senha1234'},
        format='json',
    )
    refresh_token = token_response.json()['refresh']

    refresh_response = anon_client.post(
        '/api/auth/token/refresh/',
        {'refresh': refresh_token},
        format='json',
    )

    assert refresh_response.status_code == status.HTTP_200_OK
    assert 'access' in refresh_response.json()
