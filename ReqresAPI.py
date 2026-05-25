import pytest
import requests


class ReqresAPI:
    def __init__(self,client):

        self.client = client


    def date(self):
        self.url_reg = \
            f"{self.client.base_url}/register"
        self.payload = {
            "email": "eve.holt@reqres.in",
            "password": "pistol"
        }
        # СЮДА НУЖНО ВСТАВИТЬ  КЛЮЧ
        self.headers = {
            "x-api-key":
                "free_user_3D7qAAQNsQTAVVufP6ofDxu187h"
        }


    def email(self):
        self.response = (requests.post
                         (self.url_reg, json=self.payload, headers=self.headers))
        # Если ключ верный, вернется 200
        assert self.response.status_code == 200


    def token(self):
        token = (self.response.
                 json().get("token"))
        assert token is not None


    def GET(self):
        url_user = \
            f"{self.client.base_url}/users/2"
        # Для GET-запроса ключ тоже будет нужен
        response_user = (requests.get
                         (url_user, headers=self.headers))
        assert response_user.status_code == 200
        assert response_user.json()["data"]["first_name"] == "Janet"