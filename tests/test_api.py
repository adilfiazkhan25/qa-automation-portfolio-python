import requests


def test_get_post_status_code():
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
    assert response.status_code == 200


def test_get_post_has_required_fields():
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
    data = response.json()

    assert "userId" in data
    assert "id" in data
    assert "title" in data
    assert "body" in data