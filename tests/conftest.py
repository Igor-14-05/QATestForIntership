import pytest
from api.resources import create_folder, delete_item
from utils.waiters import wait_for_resource
from utils.helpers import unique_name

@pytest.fixture(scope='module')
def test_folder():
    folder_path = unique_name("test_folder")
    resp = create_folder(folder_path)
    assert resp.status_code in (201, 409)
    if resp.status_code == 201:
        wait_for_resource(folder_path, expected_codes=(200,))
    yield folder_path
    delete_item(folder_path)
    wait_for_resource(folder_path, expected_codes=(404,), timeout=5)