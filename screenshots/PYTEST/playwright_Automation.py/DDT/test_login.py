import pytest
from login_page import LoginPage
@pytest.mark.parametrize("username,password,expected",[
    ("student","Password123","success"),
    ("student","wrong123","error"),
    ("wronguser","Password123","error"),
    ("wronguser","wrong123","error")])
def test_login(page,username,password,expected):
    page.goto("https://practicetestautomation.com/practice-test-login/")
    login=LoginPage(page)
    login.login(username,password)
    if expected=="success":
        assert "logged-in-successfully" in page.url
    else:
        assert login.get_error_message()!=""