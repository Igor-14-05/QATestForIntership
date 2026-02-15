import time
from api.yandex_disk_client_api_OLD import YandexDiskClient

def wait_for_resource(path, expected_status_codes=(200,), timeout=10, interval=1):
    """
    Ожидает, что GET /resources?path=... вернёт один из ожидаемых статус-кодов.
    Полезно для проверки создания (200) или удаления (404) ресурса.
    """
    start_time = time.time()
    while time.time() - start_time < timeout:
        response = YandexDiskClient.get_metadata(path)
        if response.status_code in expected_status_codes:
            return response
        time.sleep(interval)
    raise TimeoutError(f"Ресурс {path} не перешёл в состояние с кодами {expected_status_codes} за {timeout}с")