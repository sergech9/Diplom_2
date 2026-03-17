import pytest
import requests
import random
from urls import Urls

@pytest.fixture
def user_data():
    email = f'aboba{random.randint(1, 9999)}@ya.ru'
    password = f'password{random.randint(1, 9999)}'
    name = 'aboba'

    payload = {'email': email, 'password': password, 'name': name}
    return payload

@pytest.fixture
def create_user(user_data):
    response = requests.post(Urls.CREATE_USER, json = user_data)
    token = response.json().get('accessToken')

    yield response, user_data, token

    if token:
        requests.delete(Urls.USER_DATA, headers={'Authorization': token})

@pytest.fixture
def login_user(user_data):
    requests.post(Urls.CREATE_USER, json = user_data)
    response = requests.post(Urls.LOGIN_USER, json = user_data)
    token = response.json().get('accessToken')

    yield response, token

    if token:
        requests.delete(Urls.USER_DATA, headers={'Authorization': token})