import pytest
from api_client import create_courier, login_courier, delete_courier
from helpers import generate_random_string

@pytest.fixture
def create_and_delete_courier():
    """Фикстура создаёт курьера, возвращает его данные и id, после теста удаляет"""
    login = generate_random_string()
    password = generate_random_string()
    first_name = generate_random_string()
    
    # Создание курьера
    create_response = create_courier(login, password, first_name)
    assert create_response.status_code == 201, "Не удалось создать курьера в фикстуре"
    
    # Получение id курьера
    login_response = login_courier(login, password)
    assert login_response.status_code == 200
    courier_id = login_response.json()["id"]
    
    # Возвращаем данные для тестов
    yield {
        "login": login,
        "password": password,
        "first_name": first_name,
        "courier_id": courier_id
    }
    
    # Удаление курьера после теста
    delete_response = delete_courier(courier_id)
    # Не проверяем статус, так как курьер мог быть уже удалён в тесте