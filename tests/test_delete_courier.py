import allure
import pytest
from api_client import delete_courier, login_courier
from data import ErrorMessages

@allure.suite("Удаление курьера")
class TestDeleteCourier:

    @allure.title("Успешное удаление курьера")
    def test_delete_courier_success(self, create_and_delete_courier):
        courier_id = create_and_delete_courier["courier_id"]
        response = delete_courier(courier_id)
        assert response.status_code == 200
        assert response.json() == {"ok": True}

        # Проверяем, что курьер больше не может авторизоваться
        login_response = login_courier(
            create_and_delete_courier["login"],
            create_and_delete_courier["password"]
        )
        assert login_response.status_code == 404

    @allure.title("Удаление несуществующего курьера")
    def test_delete_nonexistent_courier(self):
        fake_id = 999999
        response = delete_courier(fake_id)
        assert response.status_code == 404
        assert response.json().get("message") == ErrorMessages.COURIER_NOT_FOUND