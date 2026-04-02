import allure
import pytest
import requests
from config import BaseURL, Endpoints
from helpers import register_new_courier_and_return_login_password, login_courier, delete_courier, create_order, cancel_order
from data import OrderData

@allure.suite("Принять заказ (дополнительное задание)")
class TestAcceptOrder:

    @allure.title("Успешное принятие заказа курьером")
    def test_accept_order_success(self):
        # Создаём курьера
        courier_data = register_new_courier_and_return_login_password()
        assert len(courier_data) == 3
        login, password, first_name = courier_data
        courier_id = login_courier(login, password)

        # Создаём заказ
        order_response = create_order(OrderData.get_order_payload())
        assert order_response.status_code == 201
        track = order_response.json()["track"]

        # Получаем order_id по треку
        get_order_response = requests.get(f"{BaseURL.BASE_URL}{Endpoints.GET_ORDER_BY_TRACK}", params={"t": track})
        assert get_order_response.status_code == 200
        order_id = get_order_response.json()["order"]["id"]

        # Принимаем заказ
        accept_response = requests.put(f"{BaseURL.BASE_URL}{Endpoints.ACCEPT_ORDER}/{order_id}", params={"courierId": courier_id})
        assert accept_response.status_code == 200
        assert accept_response.json() == {"ok": True}

        # Очистка: отменяем заказ, удаляем курьера
        cancel_order(track)
        delete_courier(courier_id)

    @allure.title("Принятие заказа без id курьера")
    def test_accept_order_no_courier_id(self):
        # Создаём заказ
        order_response = create_order(OrderData.get_order_payload())
        assert order_response.status_code == 201
        track = order_response.json()["track"]

        get_order_response = requests.get(f"{BaseURL.BASE_URL}{Endpoints.GET_ORDER_BY_TRACK}", params={"t": track})
        order_id = get_order_response.json()["order"]["id"]

        # Не передаём courierId
        accept_response = requests.put(f"{BaseURL.BASE_URL}{Endpoints.ACCEPT_ORDER}/{order_id}")
        assert accept_response.status_code == 400
        assert accept_response.json().get("message") == "Недостаточно данных для поиска"

        # Очистка
        cancel_order(track)

    @allure.title("Принятие заказа с неверным id курьера")
    def test_accept_order_invalid_courier_id(self):
        # Создаём заказ
        order_response = create_order(OrderData.get_order_payload())
        assert order_response.status_code == 201
        track = order_response.json()["track"]

        get_order_response = requests.get(f"{BaseURL.BASE_URL}{Endpoints.GET_ORDER_BY_TRACK}", params={"t": track})
        order_id = get_order_response.json()["order"]["id"]

        # Передаём несуществующий courierId
        accept_response = requests.put(f"{BaseURL.BASE_URL}{Endpoints.ACCEPT_ORDER}/{order_id}", params={"courierId": 999999})
        assert accept_response.status_code == 404
        assert accept_response.json().get("message") == "Курьера с таким id нет"

        # Очистка
        cancel_order(track)

    @allure.title("Принятие заказа без id заказа")
    def test_accept_order_no_order_id(self):
        # Создаём курьера
        courier_data = register_new_courier_and_return_login_password()
        login, password, first_name = courier_data
        courier_id = login_courier(login, password)

        # Не передаём order_id в пути
        accept_response = requests.put(f"{BaseURL.BASE_URL}{Endpoints.ACCEPT_ORDER}/", params={"courierId": courier_id})
        assert accept_response.status_code == 404  # ручка не найдена

        delete_courier(courier_id)

    @allure.title("Принятие заказа с неверным id заказа")
    def test_accept_order_invalid_order_id(self):
        # Создаём курьера
        courier_data = register_new_courier_and_return_login_password()
        login, password, first_name = courier_data
        courier_id = login_courier(login, password)

        accept_response = requests.put(f"{BaseURL.BASE_URL}{Endpoints.ACCEPT_ORDER}/999999", params={"courierId": courier_id})
        assert accept_response.status_code == 404
        assert accept_response.json().get("message") == "Заказа с таким id не существует"

        delete_courier(courier_id)