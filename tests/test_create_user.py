import allure
import pytest


@allure.feature("User registration")
class TestCreateUser:
    @allure.title("Create unique user")
    def test_create_unique_user_returns_success(self, api, created_user):
        payload, response = created_user
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert body["user"]["email"] == payload["email"]
        assert body["user"]["name"] == payload["name"]
        assert body["accessToken"]
        assert body["refreshToken"]

    @allure.title("Create existing user")
    def test_create_existing_user_returns_error(self, api, created_user):
        payload, _ = created_user

        response = api.register_user(payload)
        body = response.json()

        assert response.status_code == 403
        assert body["success"] is False
        assert body["message"] == "User already exists"

    @allure.title("Create user with missing required field")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_without_required_field_returns_error(self, api, new_user_payload, missing_field):
        new_user_payload.pop(missing_field)

        response = api.register_user(new_user_payload)
        body = response.json()

        assert response.status_code == 403
        assert body["success"] is False
        assert body["message"] == "Email, password and name are required fields"
