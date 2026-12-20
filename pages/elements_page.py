import logging
import allure
from playwright.sync_api import Page
from pages.base_page import BasePage

logger = logging.getLogger(__name__)


# Text Input
class TextInputPage(BasePage):
    PAGE_URL = "/elements/input/simple"

    def __init__(self, page: Page):
        super().__init__(page)
        self.input_field = page.locator("#id_text_string")
        self.result_text = page.locator("#result-text")
        self.error_text = page.locator("#error_1_id_text_string")

    @allure.step("Вводим в Text input значение '{text}' и нажимаем Enter")
    def enter_and_submit(self, text: str):
        logger.info(f"Вводим в Text input значение: '{text}' и нажимаем Enter")
        self.input_field.fill(text)
        self.input_field.press("Enter")


#  Email Field
class EmailInputPage(BasePage):
    PAGE_URL = "/elements/input/email"

    def __init__(self, page: Page):
        super().__init__(page)
        self.input_field = page.locator("#id_email")
        self.result_text = page.locator("#result-text")
        self.error_text = page.locator("#error_1_id_email")

    @allure.step("Вводим в Email field значение '{email}' и нажимаем Enter")
    def enter_and_submit(self, email: str):
        logger.info(f"Вводим в Email field значение: '{email}' и нажимаем Enter")
        self.input_field.fill(email)
        self.input_field.press("Enter")


# Password Field
class PasswordInputPage(BasePage):
    PAGE_URL = "/elements/input/passwd"

    def __init__(self, page: Page):
        super().__init__(page)
        self.input_field = page.locator("#id_password")
        self.result_text = page.locator("#result-text")
        self.error_text = page.locator("#error_1_id_password")

    @allure.step("Вводим пароль и нажимаем Enter")
    def enter_and_submit(self, password: str):
        logger.info(f"Вводим в Password field значение: '{password}' и нажимаем Enter")
        self.input_field.fill(password)
        self.input_field.press("Enter")


# Simple Button
class SimpleButtonPage(BasePage):
    PAGE_URL = "/elements/button/simple"

    def __init__(self, page: Page):
        super().__init__(page)
        self.click_btn = page.locator("#submit-id-submit")
        self.result_text = page.locator("#result-text")

    @allure.step("Нажимаем кнопку Click")
    def press_click_btn(self):
        logger.info("Clicking Simple button")
        self.click_btn.click()


# Look Like a Button
class LikeAButtonPage(BasePage):
    PAGE_URL = "/elements/button/like_a_button"

    def __init__(self, page: Page):
        super().__init__(page)
        self.click_btn = page.locator(".a-button")
        self.result_text = page.locator("#result-text")

    @allure.step("Нажимаем ссылку-кнопку Click")
    def press_click_btn(self):
        logger.info("Clicking Looks like a button")
        self.click_btn.click()


# Disabled Button
class DisabledButtonPage(BasePage):
    PAGE_URL = "/elements/button/disabled"

    def __init__(self, page: Page):
        super().__init__(page)
        self.state_select = page.locator("#id_select_state")
        self.submit_btn = page.locator("#submit-id-submit")
        self.result_text = page.locator("#result-text")

    @allure.step("Выбираем состояние кнопки: {state}")
    def select_state(self, state: str):
        logger.info(f"Selecting button state: {state}")
        self.state_select.select_option(label=state)

    @allure.step("Нажимаем кнопку Submit")
    def press_submit_btn(self):
        logger.info("Clicking Submit button")
        self.submit_btn.click()


# CheckBoxes
class CheckboxesPage(BasePage):
    PAGE_URL = "/elements/checkbox/mult_checkbox"

    def __init__(self, page: Page):
        super().__init__(page)
        self.checkboxes = page.locator("input[type='checkbox']")
        self.labes = page.locator("label.form-check-label")
        self.submit_btn = page.locator("#submit-id-submit")
        self.result_text = page.locator("#result-text")

    @allure.step("Отмечаем чекбоксы: {names}")
    def select_checkboxes(self, names: list[str]):
        logger.info(f"Selecting checkboxes: {names}")
        for name in names:
            self.page.get_by_label(name, exact=True).check()

    @allure.step("Нажимаем кнопку Submit")
    def press_submit_btn(self):
        logger.info("Clicking Submit button")
        self.submit_btn.click()
