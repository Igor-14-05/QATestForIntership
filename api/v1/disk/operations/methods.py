from api.yandex_disk_client_api import get_client

client = get_client()

def get_operation_status(operation_id, fields = None):
    params = {}
    if fields:
        params["fields"] = fields
    return client.request('GET', f'/operations/{operation_id}', params = params)