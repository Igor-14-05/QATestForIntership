from api.yandex_disk_client_api import get_client

client = get_client()

def get_from_trash(path, fields=None, limit=None, offset=None,
                       preview_corp=None, preview_size = None, sort = None):
    params = {"path" : path}
    if fields:
        params["fields"] = fields
    if limit:
        params["limit"] = limit
    if offset:
        params["offset"] = offset
    if preview_corp:
        params["preview_corp"] = preview_corp
    if preview_size:
        params["preview_size"] = preview_size
    if sort:
        params["sort"] = sort
    return client.request('GET', '/trash/resources', params=params)

def put_to_trash(path, fields=None, force_async=None, name = None, overwrite=None):
    params = {"path" : path}
    if fields:
        params["fields"] = fields
    if force_async:
        params["force_async"] = force_async
    if overwrite:
        params["overwrite"] = overwrite
    if name:
        params["name"] = name
    return client.request('PUT', '/trash/resources/restore', params = params)

def delete_from_trash(fields=None, force_async=None, path = None):
    params = {}
    if path:
        params["path"] = path
    if fields:
        params["fields"] = fields
    if force_async:
        params["force_async"] = force_async
    return client.request('DELETE', '/trash/resources')