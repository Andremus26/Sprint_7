import requests
import random
import string
import allure
from config import BaseURL, Endpoints

def generate_random_string(length=10):
    """Генерирует случайную строку из латинских букв нижнего регистра"""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))

@allure.step("Создать нового курьера и вернуть его учётные данные")
def register_new_courier_and_return_login_password():
    login = generate_random_string()
    password = generate_random_string()
    first_name = generate_random_string()
    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }
    response = requests.post(f"{BaseURL.BASE_URL}{Endpoints.COURIER}", data=payload)
    if response.status_code == 201:
        return [login, password, first_name]
    else:
        return []

@allure.step("Авторизовать курьера и вернуть его ID")
def login_courier(login, password):
    payload = {"login": login, "password": password}
    response = requests.post(f"{BaseURL.BASE_URL}{Endpoints.COURIER_LOGIN}", data=payload)
    if response.status_code == 200:
        return response.json().get("id")
    return None

@allure.step("Удалить курьера по ID")
def delete_courier(courier_id):
    if courier_id:
        response = requests.delete(f"{BaseURL.BASE_URL}{Endpoints.COURIER}/{courier_id}")
        return response.status_code == 200
    return False

@allure.step("Создать заказ")
def create_order(order_data):
    response = requests.post(f"{BaseURL.BASE_URL}{Endpoints.ORDERS}", json=order_data)
    return response

@allure.step("Получить заказ по его треку")
def get_order_by_track(track):
    response = requests.get(f"{BaseURL.BASE_URL}{Endpoints.GET_ORDER_BY_TRACK}", params={"t": track})
    return response

@allure.step("Принять заказ курьером")
def accept_order(order_id, courier_id):
    response = requests.put(f"{BaseURL.BASE_URL}{Endpoints.ACCEPT_ORDER}/{order_id}", params={"courierId": courier_id})
    return response

@allure.step("Отменить заказ")
def cancel_order(track):
    response = requests.put(f"{BaseURL.BASE_URL}{Endpoints.CANCEL_ORDER}", params={"track": track})
    return response