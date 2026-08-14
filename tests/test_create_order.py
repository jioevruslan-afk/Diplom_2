import allure


@allure.feature("Order creation")
class TestCreateOrder:
    @allure.title("Create order with authorization")
    def test_create_order_with_authorization_returns_success(self, api, access_token, ingredient_ids):
        response = api.create_order(ingredient_ids, access_token)
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert body["order"]["number"]

    @allure.title("Create order without authorization")
    def test_create_order_without_authorization_returns_success(self, api, ingredient_ids):
        response = api.create_order(ingredient_ids)
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert body["order"]["number"]

    @allure.title("Create order with ingredients")
    def test_create_order_with_ingredients_returns_success(self, api, ingredient_ids):
        response = api.create_order(ingredient_ids)
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True

    @allure.title("Create order without ingredients")
    def test_create_order_without_ingredients_returns_error(self, api):
        response = api.create_order([])
        body = response.json()

        assert response.status_code == 400
        assert body["success"] is False
        assert body["message"] == "Ingredient ids must be provided"

    @allure.title("Create order with invalid ingredient hash")
    def test_create_order_with_invalid_ingredient_hash_returns_error(self, api):
        response = api.create_order(["invalid_hash"])
        body = response.json()

        assert response.status_code == 400
        assert body["success"] is False
        assert body["message"] == "One or more ids provided are incorrect"
