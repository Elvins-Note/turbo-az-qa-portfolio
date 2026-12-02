import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    options = Options()
    if os.getenv("HEADLESS", "false").lower() in {"1", "true", "yes"}:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--disable-notifications")
    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(0)
    browser.set_page_load_timeout(30)
    yield browser
    browser.quit()


@pytest.fixture
def base_url():
    return os.getenv("BASE_URL", "https://turbo.az/").rstrip("/") + "/"
