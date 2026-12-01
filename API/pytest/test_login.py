def test_login(page):
    page.goto(
        "https://practicetestautomation.com/practice-test-login/"
    )

    page.locator("#username").fill("student")
    page.locator("#password").fill("Password123")
    page.locator("#submit").click()
    assert page.url.endswith("/logged-in-successfully/")