import allure
import pytest
import requests
from config import BaseURL, Endpoints
from helpers import create_order, cancel_order
from data import OrderData

@allure.suite("Получить заказ по номеру (треку) (дополнительное задание)")
class TestGetOrderByTrack:

    @allure.title("Успешное получение заказа по треку")
    def test_get_order_by_track_success(self):
        # Создаём заказ
        order_response = create_order(OrderData.get_order_payload())
        assert order_response.status_code == 201
        track = order_response.json()["track"]

        response = requests.get(f"{BaseURL.BASE_URL}{Endpoints.GET_ORDER_BY_TRACK}", params={"t": track})
        assert response.status_code == 200
        assert "order" in response.json()
        assert response.json()["order"]["track"] == track

        # Очистка
        cancel_order(track)

    @allure.title("Запрос без номера заказа")
    def test_get_order_no_track(self):
        response = requests.get(f"{BaseURL.BASE_URL}{Endpoints.GET_ORDER_BY_TRACK}")
        assert response.status_code == 400
        assert response.json().get("message") == "Недостаточно данных для поиска"

    @allure.title("Запрос с несуществующим треком")
    def test_get_order_invalid_track(self):
        fake_track = 999999
        response = requests.get(f"{BaseURL.BASE_URL}{Endpoints.GET_ORDER_BY_TRACK}", params={"t": fake_track})
        assert response.status_code == 404
        assert response.json().get("message") == "Заказ не найден"