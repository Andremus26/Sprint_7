import allure
import pytest
from api_client import create_order
from data import Colors, OrderData

@allure.suite("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с цветами")
    @pytest.mark.parametrize("color", [Colors.BLACK, Colors.GREY, Colors.BOTH, Colors.NONE])
    def test_create_order_with_colors(self, color):
        payload = OrderData.get_order_payload(color)
        response = create_order(payload)
        assert response.status_code == 201
        assert "track" in response.json()
        assert isinstance(response.json()["track"], int)