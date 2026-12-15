from login_page import loginpage
def test_valid_login(page):
    page.goto("https://practicetestautomation.com/practice-test-login/")
    login=loginpage(page)
    login.login("student","Password123")
    assert page.url.endswith("/logged-in-successfully/")