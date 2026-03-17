import requests
from urls import Urls

class TestUpdateUser:
    def test_update_user_auth_succes(self, create_user):
        _, _, token = create_user
        new_name = 'new_name'
        payload = {'name': new_name}
        headers = {'Authorization': token}

        response = requests.patch(Urls.USER_DATA, json=payload, headers=headers)

        assert response.status_code == 200
        assert response.json()['success'] is True
        assert response.json()['user']['name'] == new_name

    def test_update_user_auth_err(self, create_user):
        _, data, _ = create_user
        new_name = 'new_name'
        payload = {'name': new_name}

        response = requests.patch(Urls.USER_DATA, json=payload)

        assert response.status_code == 401
        assert response.json()['message'] == 'You should be authorised'