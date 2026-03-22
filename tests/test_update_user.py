import requests
import allure
from urls import Urls

class TestUpdateUser:
    @allure.title('Успешное обновление данных авторизованного пользователя')
    def test_update_user_auth_succes(self, create_user):
        _, _, token = create_user
        new_name = 'new_name'
        payload = {'name': new_name}
        headers = {'Authorization': token}

        with allure.step('Отправка PATCH запроса на обновление имени пользователя'):
            response = requests.patch(Urls.USER_DATA, json=payload, headers=headers)

        assert response.status_code == 200
        assert response.json()['success'] is True
        assert response.json()['user']['name'] == new_name

    @allure.title('Ошибка при попытке обновления данных без авторизации')
    def test_update_user_auth_err(self, create_user):
        _, data, _ = create_user
        new_name = 'new_name'
        payload = {'name': new_name}

        with allure.step('Отправка PATCH запроса без заголовка Authorization'):
            response = requests.patch(Urls.USER_DATA, json=payload)

        assert response.status_code == 401
        assert response.json()['message'] == 'You should be authorised'