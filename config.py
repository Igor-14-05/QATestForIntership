import os

YA_DISK_TOKEN = os.environ.get('YA_DISK_TOKEN')
BASE_URL = 'https://cloud-api.yandex.net/v1/disk'

if not YA_DISK_TOKEN:
    raise ValueError("Установите переменную окружения YA_DISK_TOKEN")