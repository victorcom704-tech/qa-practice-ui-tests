import logging
import allure
from playwright.sync_api import Page

logger = logging.getLogger(__name__)


class BasePage:
    BASE_URL = "https://www.qa-practice.com"
    PAGE_URL = None

    def __init__(self, page: Page):
        self.page = page

    @allure.step("Открываем страницу")
    def open(self):
        if self.PAGE_URL is None:
            raise ValueError(f"Укажите PAGE_URL в классе {self.__class__.__name__}")
        full_url = self.BASE_URL + self.PAGE_URL
        logger.info(f"Открываем страницу: {full_url}")
        self.page.goto(full_url, wait_until="domcontentloaded", timeout=60000)

    @allure.step("Делаем скриншот: {name}")
    def make_screenshot(self, name: str):
        path = f"screenshots/{name}.png"
        logger.info(f"Сохраняем скриншот: {path}")
        self.page.screenshot(path=path)
