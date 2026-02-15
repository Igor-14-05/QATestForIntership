from api.yandex_disk_client_api import get_client

client = get_client()

def get_public_list(public_key, fields=None, limit=None, offset=None, path = None,
                       preview_corp=None, preview_size = None, sort = None):
    params={'public_key': public_key}
    if fields:
        params["fields"] = fields
    if limit:
        params["limit"] = limit
    if offset:
        params["offset"] = offset
    if path:
        params["path"] = path
    if preview_corp:
        params["preview_corp"] = preview_corp
    if preview_size:
        params["preview_size"] = preview_size
    if sort:
        params["sort"] = sort
    return client.request('GET', '/public/resources', params = params)

def get_public_link(public_key, fields=None, path = None):
    params = {'public_key': public_key}
    if fields:
        params["fields"] = fields
    if path:
        params["path"] = path
    return client.request('GET', '/public/resources/download', params=params)

def post_save_to_disk(public_key, fields=None, force_async=None,
                      name=None, path = None, save_path=None):
    params = {'public_key': public_key}
    if fields:
        params["fields"] = fields
    if force_async:
        params["force_async"] = force_async
    if name:
        params["name"] = name
    if path:
        params["path"] = path
    if save_path:
        params["save_path"] = save_path
    return client.request('PUT', '/public/resources/save-to-disk', params=params)

