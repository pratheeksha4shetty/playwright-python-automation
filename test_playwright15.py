#GET Method
from playwright.sync_api import sync_playwright
def test_get_user():
    with sync_playwright() as p:
        request = p.request.new_context()
        response = request.get(
            "https://jsonplaceholder.typicode.com/users/1"
        )
        print("Status Code:", response.status)
        print("Response:", response.json())
        assert response.status == 200
        data = response.json()
        assert data["id"] == 1
        assert data["name"] != ""
        request.dispose()
if __name__ == "__main__":
    test_get_user()

#POST Method
from playwright.sync_api import sync_playwright
def test_post_user():
    with sync_playwright() as p:
        request = p.request.new_context()
        response = request.post(
            "https://jsonplaceholder.typicode.com/users",
            data={
                "name": "pratheeksha",
                "username": "prath",
                "email": "prath@gmail.com"
            }
        )
        print("Status Code:", response.status)
        print("Response:", response.json())
        assert response.status == 201
        data = response.json()
        assert data["name"] == "pratheeksha"
        request.dispose()
if __name__ == "__main__":
    test_post_user()

# PUT Method
from playwright.sync_api import sync_playwright
def test_put_user():
    with sync_playwright() as p:
        request=p.request.new_context()
        response=request.put("https://jsonplaceholder.typicode.com/users/1",
                             data={
                                 "id":1,
                                 "name":"pratheeksha shetty",
                                 "username":"pratheeksha",
                                 "email":"pratheekshashetty84@gmail.com"
                             }
        )
        print("status code:",response.status)
        print("Response:",response.json())
        assert response.status==200
        data=response.json()
        assert data["name"]=="pratheeksha shetty"
        request.dispose()
if __name__=="__main__":
    test_put_user()

# DELETE Method
from playwright.sync_api import sync_playwright
def test_delete_user():
    with sync_playwright() as p:
        request=p.request.new_context()
        response=request.delete("https://jsonplaceholder.typicode.com/users/1")
        print("status code:",response.status)
        assert response.status==200
        print("user deleted successfully")
        request.dispose()
if __name__=="__main__":
    test_delete_user()