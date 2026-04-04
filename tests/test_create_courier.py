import allure
import pytest
from api_client import create_courier, login_courier
from data import ErrorMessages
from helpers import generate_random_string

@allure.suite("Создание курьера")
class TestCreateCourier:

    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self, create_and_delete_courier):
        # Фикстура уже создала и удалит курьера
        # Проверяем, что курьер действительно создан (авторизация проходит)
        login_response = login_courier(
            create_and_delete_courier["login"],
            create_and_delete_courier["password"]
        )
        assert login_response.status_code == 200
        assert "id" in login_response.json()

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_cannot_create_duplicate_courier(self, create_and_delete_courier):
        login = create_and_delete_courier["login"]
        password = create_and_delete_courier["password"]
        first_name = create_and_delete_courier["first_name"]

        # Попытка создать второго с теми же данными
        response = create_courier(login, password, first_name)
        assert response.status_code == 409
        assert response.json().get("message") == ErrorMessages.LOGIN_ALREADY_USED

    @allure.title("Обязательные поля при создании курьера")
    @pytest.mark.parametrize("missing_field", ["login", "password", "firstName"])
    def test_required_fields(self, missing_field):
        base_payload = {
            "login": generate_random_string(),
            "password": generate_random_string(),
            "firstName": generate_random_string()
        }
        payload = {k: v for k, v in base_payload.items() if k != missing_field}
        response = create_courier(
            payload.get("login", ""),
            payload.get("password", ""),
            payload.get("firstName", "")
        )
        assert response.status_code == 400
        assert response.json().get("message") == ErrorMessages.NOT_ENOUGH_DATA

    @allure.title("Успешный запрос возвращает {ok:true}")
    def test_success_response_body(self, create_and_delete_courier):
        # Создание уже выполнено фикстурой, но нам нужен сам ответ создания
        # Создаём отдельно, чтобы проверить тело ответа
        login = generate_random_string()
        password = generate_random_string()
        first_name = generate_random_string()
        response = create_courier(login, password, first_name)
        assert response.status_code == 201
        assert response.json() == {"ok": True}

        # Удаляем вручную (фикстура не применяется)
        login_resp = login_courier(login, password)
        if login_resp.status_code == 200:
            from api_client import delete_courier
            delete_courier(login_resp.json()["id"])

    @allure.title("Создание курьера с уже существующим логином возвращает ошибку")
    def test_create_with_existing_login(self, create_and_delete_courier):
        login = create_and_delete_courier["login"]
        # Пытаемся создать с тем же логином, но другим паролем и именем
        response = create_courier(login, "new_password", "new_name")
        assert response.status_code == 409
        assert response.json().get("message") == ErrorMessages.LOGIN_ALREADY_USED