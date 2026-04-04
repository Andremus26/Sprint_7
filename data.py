class Colors:
    BLACK = ["BLACK"]
    GREY = ["GREY"]
    BOTH = ["BLACK", "GREY"]
    NONE = []

class OrderData:
    # Шаблон заказа – просто словарь, метод без логики
    @staticmethod
    def get_order_payload(color):
        return {
            "firstName": "Иван",
            "lastName": "Петров",
            "address": "ул. Ленина, д. 1",
            "metroStation": 1,
            "phone": "+7 123 456 78 90",
            "rentTime": 5,
            "deliveryDate": "2024-12-31",
            "comment": "тест",
            "color": color
        }

class ErrorMessages:
    LOGIN_ALREADY_USED = "Этот логин уже используется"
    NOT_ENOUGH_DATA = "Недостаточно данных для создания учетной записи"
    NOT_ENOUGH_DATA_FOR_LOGIN = "Недостаточно данных для входа"
    ACCOUNT_NOT_FOUND = "Учетная запись не найдена"
    COURIER_NOT_FOUND = "Курьера с таким id нет"
    ORDER_NOT_FOUND = "Заказа с таким id не существует"
    ORDER_NOT_FOUND_BY_TRACK = "Заказ не найден"
    NOT_ENOUGH_DATA_FOR_SEARCH = "Недостаточно данных для поиска"