import allure
import pytest
import requests
from config import BaseURL, Endpoints
from helpers import register_new_courier_and_return_login_password, delete_courier, login_courier
from data import OrderData

@allure.suite("Создание курьера")
class TestCreateCourier:

    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self):
        courier_data = register_new_courier_and_return_login_password()
        assert len(courier_data) == 3, "Не удалось создать курьера"
        login, password, first_name = courier_data

        # Проверяем, что курьер действительно создан
        courier_id = login_courier(login, password)
        assert courier_id is not None, "Курьер не авторизуется"

        # Очистка
        delete_courier(courier_id)

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_cannot_create_duplicate_courier(self):
        # Создаём первого курьера
        courier_data = register_new_courier_and_return_login_password()
        assert len(courier_data) == 3
        login, password, first_name = courier_data

        # Попытка создать второго с теми же данными
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        response = requests.post(f"{BaseURL.BASE_URL}{Endpoints.COURIER}", data=payload)
        assert response.status_code == 409, f"Ожидался код 409, получен {response.status_code}"
        assert response.json().get("message") == "Этот логин уже используется"

        # Очистка
        courier_id = login_courier(login, password)
        delete_courier(courier_id)

    @allure.title("Обязательные поля при создании курьера")
    @pytest.mark.parametrize("missing_field", ["login", "password", "firstName"])
    def test_required_fields(self, missing_field):
        base_payload = {
            "login": "test_login",
            "password": "test_pass",
            "firstName": "test_name"
        }
        payload = {k: v for k, v in base_payload.items() if k != missing_field}
        response = requests.post(f"{BaseURL.BASE_URL}{Endpoints.COURIER}", data=payload)
        assert response.status_code == 400, f"Ожидался код 400, получен {response.status_code}"
        assert response.json().get("message") == "Недостаточно данных для создания учетной записи"

    @allure.title("Успешный запрос возвращает {ok:true}")
    def test_success_response_body(self):
        # Генерируем уникальные данные
        login = "test_" + OrderData.generate_random_string(8)
        password = "pass_" + OrderData.generate_random_string(8)
        first_name = "name_" + OrderData.generate_random_string(8)
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        response = requests.post(f"{BaseURL.BASE_URL}{Endpoints.COURIER}", data=payload)
        assert response.status_code == 201
        assert response.json() == {"ok": True}

        # Очистка
        courier_id = login_courier(login, password)
        delete_courier(courier_id)

    @allure.title("Создание курьера с уже существующим логином возвращает ошибку")
    def test_create_with_existing_login(self):
        # Создаём курьера
        courier_data = register_new_courier_and_return_login_password()
        assert len(courier_data) == 3
        login, password, first_name = courier_data

        # Пытаемся создать с тем же логином, но другим паролем
        payload = {
            "login": login,
            "password": "new_password",
            "firstName": "new_name"
        }
        response = requests.post(f"{BaseURL.BASE_URL}{Endpoints.COURIER}", data=payload)
        assert response.status_code == 409
        assert response.json().get("message") == "Этот логин уже используется"

        # Очистка
        courier_id = login_courier(login, password)
        delete_courier(courier_id)