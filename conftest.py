from selenium.webdriver.chrome.options import Options
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import pytest
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import requests


@pytest.fixture
def browser():
    options = Options()
    (options.add_argument
     ('--headless=new'))
    driver = (webdriver.Chrome
              (options=options))
    yield driver
    driver.close()


@pytest.fixture(scope='session')
def client():
    session = requests.Session()
    session.base_url = "https://reqres.in/api"
    session.headers.update(
        {"Content-Type": "application/json"})
    yield session
    session.close()




