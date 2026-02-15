from api.v1.disk.trash.resources.methods import get_from_trash


def test_get_trash_info():
    path = ""
    response = get_from_trash(path)
    assert response.status_code == 200
    body = response.json()

    assert 'path' in body, "Нет информации об общем объёме"
    assert 'type' in body, "Нет информации об использованном месте"
    assert isinstance(body['path'], int)
    assert isinstance(body['type'], int)


def test_get_trash_info_with_limits():
    path = ""
    limit = 5
    response = get_from_trash(path, limit = limit)
    assert response.status_code == 200
    body = response.json()

    assert '_embedded' in body
    assert 'items' in body['_embedded']
    assert isinstance(body['_embedded']['items'], list)
    assert len(body['_embedded']['items']) <= limit
