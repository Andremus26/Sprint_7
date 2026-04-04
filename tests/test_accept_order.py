import allure
import requests
from api_client import create_order, get_order_by_track, accept_order, cancel_order, delete_courier, login_courier
from data import OrderData, ErrorMessages
from helpers import generate_random_string

@allure.suite("Принять заказ")
class TestAcceptOrder:

    @allure.title("Успешное принятие заказа курьером")
    def test_accept_order_success(self):
        # Создаём курьера
        login = generate_random_string()
        password = generate_random_string()
        first_name = generate_random_string()
        from api_client import create_courier
        create_courier(login, password, first_name)
        login_resp = login_courier(login, password)
        courier_id = login_resp.json()["id"]

        # Создаём заказ
        order_response = create_order(OrderData.get_order_payload(Colors.NONE))
        track = order_response.json()["track"]

        # Получаем order_id по треку
        get_order_response = get_order_by_track(track)
        order_id = get_order_response.json()["order"]["id"]

        # Принимаем заказ
        accept_response = accept_order(order_id, courier_id)
        assert accept_response.status_code == 200
        assert accept_response.json() == {"ok": True}

        # Очистка
        cancel_order(track)
        delete_courier(courier_id)

    @allure.title("Принятие заказа без id курьера")
    def test_accept_order_no_courier_id(self):
        # Создаём заказ
        order_response = create_order(OrderData.get_order_payload(Colors.NONE))
        track = order_response.json()["track"]
        get_order_response = get_order_by_track(track)
        order_id = get_order_response.json()["order"]["id"]

        # Не передаём courierId
        from config import BaseURL, Endpoints
        response = requests.put(f"{BaseURL.BASE_URL}{Endpoints.ACCEPT_ORDER}/{order_id}")
        assert response.status_code == 400
        assert response.json().get("message") == ErrorMessages.NOT_ENOUGH_DATA_FOR_SEARCH

        cancel_order(track)

    @allure.title("Принятие заказа с неверным id курьера")
    def test_accept_order_invalid_courier_id(self):
        order_response = create_order(OrderData.get_order_payload(Colors.NONE))
        track = order_response.json()["track"]
        get_order_response = get_order_by_track(track)
        order_id = get_order_response.json()["order"]["id"]

        response = accept_order(order_id, 999999)
        assert response.status_code == 404
        assert response.json().get("message") == ErrorMessages.COURIER_NOT_FOUND

        cancel_order(track)

    @allure.title("Принятие заказа с неверным id заказа")
    def test_accept_order_invalid_order_id(self):
        # Создаём курьера
        login = generate_random_string()
        password = generate_random_string()
        first_name = generate_random_string()
        from api_client import create_courier
        create_courier(login, password, first_name)
        login_resp = login_courier(login, password)
        courier_id = login_resp.json()["id"]

        response = accept_order(999999, courier_id)
        assert response.status_code == 404
        assert response.json().get("message") == ErrorMessages.ORDER_NOT_FOUND

        delete_courier(courier_id)