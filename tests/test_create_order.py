import allure
import pytest
import requests
from config import BaseURL, Endpoints
from data import Colors, OrderData

@allure.suite("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с цветами")
    @pytest.mark.parametrize("color", [Colors.BLACK, Colors.GREY, Colors.BOTH, Colors.NONE])
    def test_create_order_with_colors(self, color):
        payload = OrderData.get_order_payload(color)
        response = requests.post(f"{BaseURL.BASE_URL}{Endpoints.ORDERS}", json=payload)
        assert response.status_code == 201
        assert "track" in response.json()
        assert isinstance(response.json()["track"], int)