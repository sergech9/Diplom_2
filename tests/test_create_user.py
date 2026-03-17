import pytest
import requests
from urls import Urls

class TestCreateUser:

    def test_create_user_success(self, user_data):
        response = requests.post(Urls.CREATE_USER, json=user_data)
        
        assert response.status_code == 200
        assert response.json().get('success') is True
        
        token = response.json().get('accessToken')
        requests.delete(Urls.USER_DATA, headers={"Authorization": token})

    def test_create_existing_user_error(self, user_data):
        requests.post(Urls.CREATE_USER, json=user_data)
        
        response = requests.post(Urls.CREATE_USER, json=user_data)
        
        assert response.status_code == 403
        assert response.json().get('message') == "User already exists"

    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_fields_error(self, user_data, missing_field):
        del user_data[missing_field]
        
        response = requests.post(Urls.CREATE_USER, json=user_data)
        
        assert response.status_code == 403
        assert response.json().get('message') == "Email, password and name are required fields"