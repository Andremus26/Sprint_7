import allure
import pytest
from api_client import login_courier
from data import ErrorMessages
from helpers import generate_random_string

@allure.suite("Логин курьера")
class TestLoginCourier:

    @allure.title("Успешная авторизация курьера")
    def test_login_success(self, create_and_delete_courier):
        login = create_and_delete_courier["login"]
        password = create_and_delete_courier["password"]
        response = login_courier(login, password)
        assert response.status_code == 200
        assert "id" in response.json()
        assert isinstance(response.json()["id"], int)

    @allure.title("Для авторизации нужно передать все обязательные поля")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_required_fields(self, create_and_delete_courier, missing_field):
        login = create_and_delete_courier["login"]
        password = create_and_delete_courier["password"]
        if missing_field == "login":
            payload = {"password": password}
        else:
            payload = {"login": login}
        # Используем прямой requests, так как api_client требует оба поля
        import requests
        from config import BaseURL, Endpoints
        response = requests.post(f"{BaseURL.BASE_URL}{Endpoints.COURIER_LOGIN}", data=payload)
        assert response.status_code == 400
        assert response.json().get("message") == ErrorMessages.NOT_ENOUGH_DATA_FOR_LOGIN

    @allure.title("Ошибка при неправильном логине")
    def test_wrong_login(self, create_and_delete_courier):
        login = create_and_delete_courier["login"]
        password = create_and_delete_courier["password"]
        response = login_courier("wrong_login", password)
        assert response.status_code == 404
        assert response.json().get("message") == ErrorMessages.ACCOUNT_NOT_FOUND

    @allure.title("Ошибка при неправильном пароле")
    def test_wrong_password(self, create_and_delete_courier):
        login = create_and_delete_courier["login"]
        password = create_and_delete_courier["password"]
        response = login_courier(login, "wrong_password")
        assert response.status_code == 404
        assert response.json().get("message") == ErrorMessages.ACCOUNT_NOT_FOUND

    @allure.title("Авторизация несуществующего пользователя")
    def test_nonexistent_user(self):
        response = login_courier("nonexistent", "pass")
        assert response.status_code == 404
        assert response.json().get("message") == ErrorMessages.ACCOUNT_NOT_FOUND