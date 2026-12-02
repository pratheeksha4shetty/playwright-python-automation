
def test_login_page(page):

    # Open login page
    page.goto(
        "https://practicetestautomation.com/practice-test-login/"
    )

    # Take full-page screenshot
    page.screenshot(
        path="screenshots/fullpage.png",
        full_page=True
    )

    # Verify page title
    assert page.title() == "Test Login | Practice Test Automation"

    # Verify login form is visible
    assert page.locator("#username").is_visible()

    assert page.locator("#password").is_visible()

    assert page.locator("#submit").is_visible()
