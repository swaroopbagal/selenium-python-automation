import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture

def driver():
    """Create and close a fresh Chrome browser for each test."""
    options = Options()
    options.add_argument("--start-maximized")
    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(5)
    yield browser
    browser.quit()
