import allure
import requests
from config import BaseURL, Endpoints

@allure.suite("Список заказов")
class TestOrdersList:

    @allure.title("Получение списка заказов возвращает массив")
    def test_orders_list_is_list(self):
        response = requests.get(f"{BaseURL.BASE_URL}{Endpoints.ORDERS_LIST}")
        assert response.status_code == 200
        # В ответе приходит объект с полем orders, содержащим список
        orders = response.json().get("orders")
        assert isinstance(orders, list), "Поле orders не является списком"
        # Можно также проверить, что список не пуст (но это не обязательно)