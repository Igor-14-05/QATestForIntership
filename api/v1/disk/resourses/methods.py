from api.yandex_disk_client_api import get_client

client = get_client()

def get_metadata(path, fields=None, limit=None, offset=None,
                       preview_corp=None, preview_size = None, sort = None):
    params = {'path': path}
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
    return client.request('GET', '/resources', params=params)

def create_folder(path, fields=None):
    params = {'path': path}
    if fields:
        params["fields"] = fields
    return client.request('PUT', '/resources', params=params)

def copy_resource(src, path, fields = None, force_async = None, overwrite = None):
    params = {'path': path,
              'from' : src}
    if fields:
        params["fields"] = fields
    if force_async:
        params["force_async"] = force_async
    if overwrite:
        params["overwrite"] = overwrite
    return client.request('POST', '/resources/copy', params=params)

def update_file(path, body, fields = None):
    params = {'path': path}
    if fields:
        params["fields"] = fields
    return client.request('POST', '/resources/upload', params=params, json=body)

def delete_item(path, fields = None, force_async = None, md5 = None, permanently = None):
    params = {'path': path}
    if fields:
        params["fields"] = fields
    if force_async:
        params["force_async"] = force_async
    if md5:
        params["md5"] = md5
    if permanently:
        params["permanently"] = permanently
    return client.request('DELETE', '/resources', params=params)
