import requests
import allure
from config import BaseURL, Endpoints
from helpers import generate_random_string

@allure.step("Создать курьера")
def create_courier(login, password, first_name):
    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }
    return requests.post(f"{BaseURL.BASE_URL}{Endpoints.COURIER}", data=payload)

@allure.step("Авторизовать курьера")
def login_courier(login, password):
    payload = {"login": login, "password": password}
    return requests.post(f"{BaseURL.BASE_URL}{Endpoints.COURIER_LOGIN}", data=payload)

@allure.step("Удалить курьера")
def delete_courier(courier_id):
    return requests.delete(f"{BaseURL.BASE_URL}{Endpoints.COURIER}/{courier_id}")

@allure.step("Создать заказ")
def create_order(order_data):
    return requests.post(f"{BaseURL.BASE_URL}{Endpoints.ORDERS}", json=order_data)

@allure.step("Получить список заказов")
def get_orders_list():
    return requests.get(f"{BaseURL.BASE_URL}{Endpoints.ORDERS_LIST}")

@allure.step("Получить заказ по треку")
def get_order_by_track(track):
    return requests.get(f"{BaseURL.BASE_URL}{Endpoints.GET_ORDER_BY_TRACK}", params={"t": track})

@allure.step("Принять заказ курьером")
def accept_order(order_id, courier_id):
    return requests.put(f"{BaseURL.BASE_URL}{Endpoints.ACCEPT_ORDER}/{order_id}", params={"courierId": courier_id})

@allure.step("Отменить заказ")
def cancel_order(track):
    return requests.put(f"{BaseURL.BASE_URL}{Endpoints.CANCEL_ORDER}", params={"track": track})