"""
Arquivo para inclusão de type
para evitar erros do tipo
'Cannot access attribute'
nos arquivos tests.py
"""
from typing import Any, Protocol

import pytest
from django.contrib.auth.models import User
from rest_framework.test import APIClient


class APIResponse(Protocol):
    status_code: int

    def json(self) -> Any: ...


class TypedAPIClient(APIClient):
    def get(self, *args: Any, **kwargs: Any) -> APIResponse:
        return super().get(*args, **kwargs)  # type: ignore[return-value]

    def post(self, *args: Any, **kwargs: Any) -> APIResponse:
        return super().post(*args, **kwargs)  # type: ignore[return-value]

    def patch(self, *args: Any, **kwargs: Any) -> APIResponse:
        return super().patch(*args, **kwargs)  # type: ignore[return-value]

    def delete(self, *args: Any, **kwargs: Any) -> APIResponse:
        return super().delete(*args, **kwargs)  # type: ignore[return-value]


@pytest.fixture
def anon_client() -> TypedAPIClient:
    return TypedAPIClient()


@pytest.fixture
def api_client(db: Any) -> TypedAPIClient:
    user = User.objects.create_user(username='testuser', password='testpassword123')
    client = TypedAPIClient()
    client.force_authenticate(user=user)
    return client
