from api.v1.disk.methods import get_disk_info


def test_get_disk_info():
    response = get_disk_info()
    assert response.status_code == 200
    body = response.json()
    assert 'total_space' in body, "Нет информации об общем объёме"
    assert 'used_space' in body, "Нет информации об использованном месте"
    assert isinstance(body['total_space'], int)
    assert isinstance(body['used_space'], int)

def test_get_disk_info_incorrect_extra_fields():
    response = get_disk_info(extra_fields=12)
    assert response.status_code == 400
    body = response.json()
    assert 'error' in body, "Нет ошибки"
    assert 'description' in body, "нет описания"
    assert isinstance(body['error'], str)
    assert isinstance(body['description'], str)
