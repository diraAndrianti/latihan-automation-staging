import pytest
from selenium import webdriver

import config


@pytest.fixture
def driver():
    if config.BROWSER != "chrome":
        raise ValueError(f"Browser belum didukung: {config.BROWSER}")
    options = webdriver.ChromeOptions()
    if config.HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()
