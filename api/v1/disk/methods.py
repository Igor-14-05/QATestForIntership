from api.yandex_disk_client_api import get_client

client = get_client()

def get_disk_info(extra_fields = None, fields = None):
    params = {}
    if extra_fields:
        params["extra_fields"] = extra_fields
    if fields:
        params["fields"] = fields

    return client.request('GET', '', params = params)


