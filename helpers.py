import requests
from urls import Urls
import random

class Helper:
    @staticmethod
    def get_ingredient_hashes():
        response = requests.get(Urls.INGREDIENTS)
        return [item["_id"] for item in response.json()["data"][:2]]
    
    @staticmethod
    def generate_user_payload():
        num = random.randint(1, 9999)
        return {
            'email': f'aboba{num}@ya.ru', 
            'password': f'pass{num}', 
            'name': 'aboba'
        }