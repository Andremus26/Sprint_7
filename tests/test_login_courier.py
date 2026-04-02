import allure
import pytest
import requests
from config import BaseURL, Endpoints
from helpers import register_new_courier_and_return_login_password, delete_courier, login_courier

@allure.suite("Логин курьера")
class TestLoginCourier:

    @allure.title("Успешная авторизация курьера")
    def test_login_success(self):
        courier_data = register_new_courier_and_return_login_password()
        assert len(courier_data) == 3
        login, password, first_name = courier_data

        courier_id = login_courier(login, password)
        assert courier_id is not None
        assert isinstance(courier_id, int)

        # Очистка
        delete_courier(courier_id)

    @allure.title("Для авторизации нужно передать все обязательные поля")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_required_fields(self, missing_field):
        # Создаём курьера для проверки
        courier_data = register_new_courier_and_return_login_password()
        assert len(courier_data) == 3
        login, password, first_name = courier_data

        payload = {"login": login, "password": password}
        del payload[missing_field]
        response = requests.post(f"{BaseURL.BASE_URL}{Endpoints.COURIER_LOGIN}", data=payload)
        assert response.status_code == 400
        assert response.json().get("message") == "Недостаточно данных для входа"

        # Очистка
        courier_id = login_courier(login, password)
        delete_courier(courier_id)

    @allure.title("Ошибка при неправильном логине или пароле")
    @pytest.mark.parametrize("wrong_field", ["login", "password"])
    def test_wrong_credentials(self, wrong_field):
        courier_data = register_new_courier_and_return_login_password()
        assert len(courier_data) == 3
        login, password, first_name = courier_data

        if wrong_field == "login":
            payload = {"login": "wrong_login", "password": password}
        else:
            payload = {"login": login, "password": "wrong_password"}

        response = requests.post(f"{BaseURL.BASE_URL}{Endpoints.COURIER_LOGIN}", data=payload)
        assert response.status_code == 404
        assert response.json().get("message") == "Учетная запись не найдена"

        # Очистка
        courier_id = login_courier(login, password)
        delete_courier(courier_id)

    @allure.title("Авторизация несуществующего пользователя")
    def test_nonexistent_user(self):
        payload = {"login": "nonexistent", "password": "pass"}
        response = requests.post(f"{BaseURL.BASE_URL}{Endpoints.COURIER_LOGIN}", data=payload)
        assert response.status_code == 404
        assert response.json().get("message") == "Учетная запись не найдена"

    @allure.title("Успешный запрос возвращает id курьера")
    def test_success_returns_id(self):
        courier_data = register_new_courier_and_return_login_password()
        assert len(courier_data) == 3
        login, password, first_name = courier_data

        response = requests.post(f"{BaseURL.BASE_URL}{Endpoints.COURIER_LOGIN}", data={"login": login, "password": password})
        assert response.status_code == 200
        assert "id" in response.json()
        assert isinstance(response.json()["id"], int)

        # Очистка
        delete_courier(response.json()["id"])