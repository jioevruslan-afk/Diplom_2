import pytest

from api_client import StellarBurgersApi
from helpers import unique_user_payload


@pytest.fixture
def api() -> StellarBurgersApi:
    return StellarBurgersApi()


@pytest.fixture
def new_user_payload() -> dict:
    return unique_user_payload()


@pytest.fixture
def created_user(api, new_user_payload):
    response = api.register_user(new_user_payload)
    access_token = response.json().get("accessToken")
    yield new_user_payload, response
    if access_token:
        api.delete_user(access_token)


@pytest.fixture
def access_token(created_user) -> str:
    _, response = created_user
    return response.json()["accessToken"]


@pytest.fixture
def ingredient_ids(api) -> list[str]:
    response = api.get_ingredients()
    return [ingredient["_id"] for ingredient in response.json()["data"][:2]]
