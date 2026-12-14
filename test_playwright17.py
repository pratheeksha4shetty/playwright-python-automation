import re
from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("http://devujjval.mortiles.com/")
    page.locator("input[name=\"username\"]").fill("mamta.gondi")
    page.locator("input[name=\"userpwd\"]").click()
    page.locator("input[name=\"userpwd\"]").press("CapsLock")
    page.locator("input[name=\"userpwd\"]").fill("P")
    page.locator("input[name=\"userpwd\"]").press("CapsLock")
    page.locator("input[name=\"userpwd\"]").fill("Password@123")
    page.get_by_role("button", name="Sign In").click()
    page.get_by_role("heading", name="Order").click()
    page.get_by_role("link", name="Order Management").click()
    page.get_by_role("link", name="Order (List)", exact=True).click()
    page.locator("select[name=\"cmbOrderStatus\"]").select_option("59")
    page.get_by_role("button", name="Search").click()
    page.get_by_role("link", name="ALLIE-Q-").click()
    page.get_by_role("button", name="Edit CE Form").click()
   