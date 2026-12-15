import requests

def test_get_user():

    url = "https://reqres.in/api/users/2"

    response = requests.get(url)

    assert response.status_code == 200

    data = response.json()

    assert "data" in data
    assert data["data"]["id"] == 2


def test_create_user():

    url = "https://reqres.in/api/users"

    payload = {
        "name": "Pratheeksha",
        "job": "QA Engineer"
    }

    response = requests.post(url, json=payload)

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "Pratheeksha"
    assert data["job"] == "QA Engineer"



def test_update_user():

    url = "https://reqres.in/api/users/2"

    payload = {
        "name": "Pratheeksha",
        "job": "Automation Tester"
    }

    response = requests.put(url, json=payload)

    assert response.status_code == 200

    data = response.json()

    assert data["job"] == "Automation Tester"



def test_delete_user():

    url = "https://reqres.in/api/users/2"

    response = requests.delete(url)

    assert response.status_code == 204



def test_patch_user():

    url = "https://reqres.in/api/users/2"

    payload = {
        "job": "Senior QA Engineer"
    }

    response = requests.patch(url, json=payload)

    assert response.status_code == 200

    data = response.json()

    assert data["job"] == "Senior QA Engineer"
