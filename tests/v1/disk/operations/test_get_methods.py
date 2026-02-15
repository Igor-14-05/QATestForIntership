from api.v1.disk.operations.methods import get_operation_status


def test_get_operation_status():
    response = get_operation_status(12)
    assert response.status_code == 200
    body = response.json()
    assert 'status' in body, "Нет информации о статусе"
    assert isinstance(body['status'], str)