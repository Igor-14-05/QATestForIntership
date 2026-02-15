from api.v1.disk.trash.resources.methods import delete_from_trash


def test_delete_folder(test_folder):
    folder = f"{test_folder}/to_delete"
    response = delete_from_trash(path=folder)
    assert response.status_code == 204, f"Не удалось удалить: {response.text}"
