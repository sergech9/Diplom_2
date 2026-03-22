import requests
import allure
from urls import Urls

class TestGetOrders:
    @allure.title('Успешное получение заказов авторизованным пользователем')
    def test_get_user_orders_authorized_success(self, create_user):
        _, _, token = create_user
        headers = {"Authorization": token}

        with allure.step('Отправка GET запроса на получение списка заказов пользователя'):
            response = requests.get(Urls.ORDERS, headers=headers)

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "orders" in response.json()

    @allure.title('Ошибка при попытке получения заказов без авторизации')
    def test_get_user_orders_unauthorized_error(self):
        with allure.step('Отправка GET запроса на получение заказов без токена авторизации'):
            response = requests.get(Urls.ORDERS)

        assert response.status_code == 401
        assert response.json()["message"] == "You should be authorised"