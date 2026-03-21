from faker import Faker
from uuid import uuid4


fake = Faker()


class UserData:
    @staticmethod
    def get_user_for_register():
        return {
            "email": f"test_{uuid4().hex}@test.ru",
            "password": "123456",
            "name": fake.name(),
        }


def generate_email():
    return fake.email()


def return_order_status():
    return "Выполнен"
