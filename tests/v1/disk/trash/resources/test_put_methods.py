from api.v1.disk.trash.resources.methods import put_to_trash


def test_recovery_from_trash():
    folder_name = 'put_test_unique'
    path = ""
    response = put_to_trash(path, name = folder_name)
    assert response.status_code == 201
    body = response.json()
    assert 'method' in body
    assert 'href' in body
