import pytest
import requests
from urls import Urls

class TestUserLogin:

    def test_login_existing_user_success(self, create_user):
        _, user_data, _ = create_user
        
        payload = {
            "email": user_data["email"],
            "password": user_data["password"]
        }
        
        response = requests.post(Urls.LOGIN_USER, json=payload)
        
        assert response.status_code == 200
        assert response.json().get("success") is True
        assert "accessToken" in response.json()
        assert "refreshToken" in response.json()
        assert response.json()["user"]["email"] == user_data["email"].lower()

    @pytest.mark.parametrize("email, password", [
        ("wrong_email_123@yandex.ru", "password5291"), 
        ("aboba@yandex.ru", "wrong_password_777"),      
        ("", "")                                        
    ])
    def test_login_invalid_credentials_error(self, email, password):
        payload = {
            "email": email,
            "password": password
        }
        
        response = requests.post(Urls.LOGIN_USER, json=payload)
        
        assert response.status_code == 401
        assert response.json().get("success") is False
        assert response.json().get("message") == "email or password are incorrect"