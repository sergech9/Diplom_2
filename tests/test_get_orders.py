import requests
from urls import Urls

class TestGetOrders:

    def test_get_user_orders_authorized_success(self, create_user):
        _, _, token = create_user
        headers = {"Authorization": token}

        response = requests.get(Urls.ORDERS, headers=headers)

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "orders" in response.json()

    def test_get_user_orders_unauthorized_error(self):
        response = requests.get(Urls.ORDERS)

        assert response.status_code == 401
        assert response.json()["message"] == "You should be authorised"