import requests

from constants import (
    BASE_URL,
    DELETE_USER_ENDPOINT,
    INGREDIENTS_ENDPOINT,
    LOGIN_USER_ENDPOINT,
    ORDERS_ENDPOINT,
    REGISTER_USER_ENDPOINT,
)


class StellarBurgersApi:
    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url

    def register_user(self, payload: dict) -> requests.Response:
        return requests.post(f"{self.base_url}{REGISTER_USER_ENDPOINT}", json=payload)

    def login_user(self, payload: dict) -> requests.Response:
        return requests.post(f"{self.base_url}{LOGIN_USER_ENDPOINT}", json=payload)

    def delete_user(self, access_token: str) -> requests.Response:
        return requests.delete(
            f"{self.base_url}{DELETE_USER_ENDPOINT}",
            headers=self.auth_headers(access_token),
        )

    def get_ingredients(self) -> requests.Response:
        return requests.get(f"{self.base_url}{INGREDIENTS_ENDPOINT}")

    def create_order(self, ingredients: list | None = None, access_token: str | None = None) -> requests.Response:
        headers = self.auth_headers(access_token) if access_token else None
        payload = {"ingredients": ingredients} if ingredients is not None else {}
        return requests.post(f"{self.base_url}{ORDERS_ENDPOINT}", json=payload, headers=headers)

    @staticmethod
    def auth_headers(access_token: str) -> dict:
        return {"Authorization": access_token}
