import allure


@allure.feature("User login")
class TestLoginUser:
    @allure.title("Login existing user")
    def test_login_existing_user_returns_success(self, api, created_user):
        payload, _ = created_user

        response = api.login_user({"email": payload["email"], "password": payload["password"]})
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert body["user"]["email"] == payload["email"]
        assert body["user"]["name"] == payload["name"]
        assert body["accessToken"]
        assert body["refreshToken"]

    @allure.title("Login with wrong login and password")
    def test_login_with_wrong_credentials_returns_error(self, api):
        response = api.login_user({"email": "wrong_user@example.com", "password": "wrong_password"})
        body = response.json()

        assert response.status_code == 401
        assert body["success"] is False
        assert body["message"] == "email or password are incorrect"
