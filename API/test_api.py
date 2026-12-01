def test_get(api_request):
    response=api_request.get("/users/1")
    assert response.status==200
    data=response.json()
    assert data["id"]==1
def test_post(api_request):
    response=api_request.post("/users",
                              data={
                                  "name":"pratheeksha",
                                  "username":"prath",
                                  "email":"prath@gmail.com"
                              }
    )
    assert response.status==201
    assert response.json()["name"]=="pratheeksha"
def test_put(api_request):
    response=api_request.put("/users/1",
                             data={
                                 "id":1,
                                 "name":"updated user",
                                 "username":"updated",
                                 "email":"updated@gmail.com"
                             }
    )
    assert response.status==200
    assert response.json()["name"]=="updated user"
def test_delete(api_request):
    response=api_request.delete("/users/1")
    assert response.status==200