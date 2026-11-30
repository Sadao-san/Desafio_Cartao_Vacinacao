"""
Arquivo para inclusão de type
para evitar erros do tipo
'Cannot access attribute'
nos arquivos tests.py
"""
from typing import Any, Protocol

import pytest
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
def api_client() -> TypedAPIClient:
    return TypedAPIClient()
