import requests
import allure
from urls import Urls
from helpers import Helper

class TestCreateOrder:
    @allure.title('Успешное создание заказа авторизованным пользователем')
    def test_create_order_authorized_success(self, create_user):
        _, _, token = create_user
        ingredients = Helper.get_ingredient_hashes()
        payload = {"ingredients": ingredients}
        headers = {"Authorization": token}
        
        with allure.step('Отправка POST запроса на создание заказа'):
            response = requests.post(Urls.ORDERS, json=payload, headers=headers)

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "order" in response.json()

    @allure.title('Проверка ошибки при создании заказа с невалидным хешем ингредиента')
    def test_create_order_invalid_hash_error(self):
        payload = {"ingredients": ["invalid_hash_123"]}
        
        with allure.step('Отправка POST запроса с невалидным хешем ингредиента'):
            response = requests.post(Urls.ORDERS, json=payload)

        assert response.status_code == 500 

    @allure.title('Ошибка 400 при создании заказа без ингредиентов')
    def test_create_order_no_ingredients_error(self, create_user):
        _, _, token = create_user
        payload = {"ingredients": []}
        headers = {"Authorization": token}

        with allure.step('Отправка POST запроса без списка ингредиентов'):
            response = requests.post(Urls.ORDERS, json=payload, headers=headers)

        assert response.status_code == 400
        assert response.json()["message"] == "Ingredient ids must be provided"