from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver, base_url: str):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, 15)

    def open_homepage(self):
        self.driver.get(self.base_url)

    def document_is_ready(self) -> bool:
        return self.driver.execute_script("return document.readyState") == "complete"
