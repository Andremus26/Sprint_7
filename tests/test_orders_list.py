import allure
from api_client import get_orders_list

@allure.suite("Список заказов")
class TestOrdersList:

    @allure.title("Получение списка заказов возвращает массив")
    def test_orders_list_is_list(self):
        response = get_orders_list()
        assert response.status_code == 200
        orders = response.json().get("orders")
        assert isinstance(orders, list)