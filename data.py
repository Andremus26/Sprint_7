class Colors:
    BLACK = ["BLACK"]
    GREY = ["GREY"]
    BOTH = ["BLACK", "GREY"]
    NONE = []

class OrderData:
    @staticmethod
    def get_order_payload(color=None):
        return {
            "firstName": "Иван",
            "lastName": "Петров",
            "address": "ул. Ленина, д. 1",
            "metroStation": 1,
            "phone": "+7 123 456 78 90",
            "rentTime": 5,
            "deliveryDate": "2024-12-31",
            "comment": "тест",
            "color": color if color is not None else []
        }