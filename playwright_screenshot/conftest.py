
import pytest
import re
from pathlib import Path
from playwright.sync_api import sync_playwright

# Create folders automatically
Path("screenshots").mkdir(exist_ok=True)
Path("videos").mkdir(exist_ok=True)


# Pytest hook to identify test results
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    setattr(item, "rep_" + report.when, report)


# Playwright page fixture
@pytest.fixture
def page(request):

    with sync_playwright() as p:

        # Launch browser
        browser = p.chromium.launch(
            headless=False,
            slow_mo=1000
        )

        # Enable video recording
        context = browser.new_context(
            record_video_dir="videos/"
        )

        page = context.new_page()

        # Provide page to test
        yield page

        # Capture screenshot if test fails
        if hasattr(request.node, "rep_call"):

            if request.node.rep_call.failed:

                filename = re.sub(
                    r"[^A-Za-z0-9_.-]+",
                    "-",
                    request.node.name
                )

                page.screenshot(
                    path=f"screenshots/{filename}.png",
                    full_page=True
                )

        # Close context to save video
        context.close()

        # Close browser
        browser.close()
