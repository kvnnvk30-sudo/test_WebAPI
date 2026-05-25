from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager



class ReqresPage:
    def __init__(self,browser):
        self.browser = browser
        self.wait = WebDriverWait(browser,10)




    def open(self):
        (self.browser.get
         ("https://reqres.in"))


    def reqres(self):
        res = (self.wait.until
               (EC.element_to_be_clickable
                ((By.CSS_SELECTOR, "span[class^='text-[15px]']"))))
        assert "ReqRes" in res.text


    def source(self):
        source = self.browser.page_source
        assert "reqres.in" in source, "Текст не найден в исходном коде страницы"

