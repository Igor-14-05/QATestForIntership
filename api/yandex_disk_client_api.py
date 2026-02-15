import requests
from config import BASE_URL, YA_DISK_TOKEN

class YandexDiskClient:
    def __init__(self):
        self.base_url = BASE_URL
        self.session = requests.Session()
        self.session.headers.update({'Authorization': f'OAuth {YA_DISK_TOKEN}'})

    def request(self, method, endpoint, params=None, json=None):
        """Универсальный метод для выполнения HTTP-запросов."""
        url = f"{self.base_url}{endpoint}"
        response = self.session.request(method, url, params=params, json=json)
        return response

#создание экземпляра клиента
_client = YandexDiskClient()


def get_client():
    return _client