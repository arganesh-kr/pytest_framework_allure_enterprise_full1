import pytest, allure
from playwright.sync_api import sync_playwright
@allure.feature('UI')
@pytest.mark.ui
def test_ui_login():
    with sync_playwright() as p:
        b=p.chromium.launch(headless=True); page=b.new_page(); page.goto('https://example.com')
        allure.attach(page.screenshot(),'ss', allure.attachment_type.PNG); b.close()
        assert page.title() is not None
