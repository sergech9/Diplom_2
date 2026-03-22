import pytest
import requests
from urls import Urls
from helpers import Helper

@pytest.fixture
def create_user():
    payload = Helper.generate_user_payload()
    response = requests.post(Urls.CREATE_USER, json = payload)
    token = response.json().get('accessToken')

    yield response, payload, token

    if token:
        requests.delete(Urls.USER_DATA, headers={'Authorization': token})

@pytest.fixture
def login_user():
    payload = Helper.generate_user_payload()
    requests.post(Urls.CREATE_USER, json = payload)
    response = requests.post(Urls.LOGIN_USER, json = payload)
    token = response.json().get('accessToken')

    yield response, token

    if token:
        requests.delete(Urls.USER_DATA, headers={'Authorization': token})