import pytest
import requests
import allure
from urls import Urls
from helpers import Helper

class TestCreateUser:
    @allure.title('Успешное создание нового пользователя')
    def test_create_user_success(self):
        payload = Helper.generate_user_payload()

        with allure.step('Отправка POST запроса на регистрацию пользователя'):
            response = requests.post(Urls.CREATE_USER, json=payload)
        
        assert response.status_code == 200
        assert response.json().get('success') is True
        
        token = response.json().get('accessToken')

        with allure.step('Удаление пользователя'):
            requests.delete(Urls.USER_DATA, headers={"Authorization": token})

    @allure.title('Ошибка при попытке регистрации уже существующего пользователя')
    def test_create_existing_user_error(self):
        payload = Helper.generate_user_payload()

        with allure.step('Первичная регистрация пользователя'):
            requests.post(Urls.CREATE_USER, json=payload)
        
        with allure.step('Повторная регистрация того же пользователя'):
            response = requests.post(Urls.CREATE_USER, json=payload)
        
        assert response.status_code == 403
        assert response.json().get('message') == "User already exists"

    @allure.title('Ошибка регистрации при отсутствии обязательного поля: {missing_field}')
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_fields_error(self, missing_field):
        payload = Helper.generate_user_payload()
        del payload[missing_field]
        
        with allure.step(f'Отправка запроса на регистрацию без поля: {missing_field}'):
            response = requests.post(Urls.CREATE_USER, json=payload)
        
        assert response.status_code == 403
        assert response.json().get('message') == "Email, password and name are required fields"