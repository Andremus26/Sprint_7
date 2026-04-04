import allure
from api_client import create_order, get_order_by_track, cancel_order
from data import OrderData, Colors, ErrorMessages

@allure.suite("Получить заказ по треку")
class TestGetOrderByTrack:

    @allure.title("Успешное получение заказа по треку")
    def test_get_order_by_track_success(self):
        order_response = create_order(OrderData.get_order_payload(Colors.NONE))
        track = order_response.json()["track"]

        response = get_order_by_track(track)
        assert response.status_code == 200
        assert "order" in response.json()
        assert response.json()["order"]["track"] == track

        cancel_order(track)

    @allure.title("Запрос без номера заказа")
    def test_get_order_no_track(self):
        from config import BaseURL, Endpoints
        import requests
        response = requests.get(f"{BaseURL.BASE_URL}{Endpoints.GET_ORDER_BY_TRACK}")
        assert response.status_code == 400
        assert response.json().get("message") == ErrorMessages.NOT_ENOUGH_DATA_FOR_SEARCH

    @allure.title("Запрос с несуществующим треком")
    def test_get_order_invalid_track(self):
        response = get_order_by_track(999999)
        assert response.status_code == 404
        assert response.json().get("message") == ErrorMessages.ORDER_NOT_FOUND_BY_TRACK