import requests
from urls import Urls

class TestCreateOrder:

    def get_ingredient_hashes(self):
        response = requests.get(Urls.INGREDIENTS)
        ingredients = response.json()["data"]
        return [ingredients[0]["_id"], ingredients[1]["_id"]]

    def test_create_order_authorized_success(self, create_user):
        _, _, token = create_user
        ingredients = self.get_ingredient_hashes()
        payload = {"ingredients": ingredients}
        headers = {"Authorization": token}

        response = requests.post(Urls.ORDERS, json=payload, headers=headers)

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "order" in response.json()

    def test_create_order_invalid_hash_error(self):
        payload = {"ingredients": ["invalid_hash_123"]}
        
        response = requests.post(Urls.ORDERS, json=payload)

        assert response.status_code == 500 

    def test_create_order_no_ingredients_error(self, create_user):
        _, _, token = create_user
        payload = {"ingredients": []}
        headers = {"Authorization": token}

        response = requests.post(Urls.ORDERS, json=payload, headers=headers)

        assert response.status_code == 400
        assert response.json()["message"] == "Ingredient ids must be provided"