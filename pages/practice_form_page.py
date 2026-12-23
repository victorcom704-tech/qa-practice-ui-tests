import logging
import allure
from playwright.sync_api import Page
from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class PracticeFormPage(BasePage):
    PAGE_URL = "/forms/practice-form"

    def __init__(self, page: Page):
        super().__init__(page)
        self.first_name = page.locator("#firstName")
        self.last_name = page.locator("#lastName")
        self.email = page.locator("#userEmail")
        self.mobile = page.locator("#userNumber")
        self.date_of_birth = page.locator("#dateOfBirthInput")
        self.subjects = page.locator("#subjectsAutocomplete")
        self.picture = page.locator("#uploadPicture")
        self.current_address = page.locator("#currentAddress")
        self.state = page.locator(".custom-dropdown-control").get_by_text(
            "Select State", exact=True
        )
        self.city = page.locator(".custom-dropdown-control").get_by_text(
            "Select City", exact=True
        )
        self.submit_btn = page.locator("#submit-id-submit")

        self.modal_title = page.locator("#resultsModalLabel")
        self.modal_table = page.locator("#resultsTable")

        self.email_error = page.locator("text=Enter a valid email address.")
        self.mobile_error = page.locator("text=Mobile number must be exactly 10 digits")

    @allure.step(
        "Вводим личные данные: {first_name} {last_name}, email: {email}, телефон: {mobile}"
    )
    def fill_personal_info(
        self, first_name: str, last_name: str, email: str, mobile: str
    ):
        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        self.email.fill(email)
        self.mobile.fill(mobile)

    @allure.step("Выбираем пол: {gender}")
    def select_gender(self, gender: str):
        self.page.get_by_label(gender, exact=True).check()

    @allure.step("Выбираем дату рождения (день): {day}")
    def select_birth_day(self, day: str):
        self.date_of_birth.click()
        self.page.get_by_text(day, exact=True).click()

    @allure.step("Выбираем предмет: {subject}")
    def select_subject(self, subject: str):
        self.subjects.fill(subject)
        self.page.get_by_text(subject, exact=True).click()

    @allure.step("Отмечаем хобби: {hobbies}")
    def select_hobbies(self, hobbies: list[str]):
        for hobby in hobbies:
            self.page.get_by_label(hobby, exact=True).check()

    @allure.step("Загружаем файл: {picture_path}")
    def upload_picture(self, picture_path: str):
        self.picture.set_input_files(picture_path)

    @allure.step("Заполняем адрес: {address}")
    def fill_address(self, address: str):
        self.current_address.fill(address)

    @allure.step("Выбираем штат '{state}' и город '{city}'")
    def select_state_and_city(self, state: str, city: str):
        self.state.click()
        self.page.get_by_text(state, exact=True).last.click()
        self.city.click()
        self.page.get_by_text(city, exact=True).last.click()

    @allure.step("Заполняем форму регистрации студента ({first_name} {last_name})")
    def fill_form(
        self,
        first_name: str,
        last_name: str,
        email: str,
        gender: str,
        mobile: str,
        day: str,
        subject: str,
        hobbies: list[str],
        picture_path: str,
        address: str,
        state: str,
        city: str,
    ):
        logger.info("Filling Student Registration Form")
        self.fill_personal_info(first_name, last_name, email, mobile)
        self.select_gender(gender)
        self.select_birth_day(day)
        self.select_subject(subject)
        self.select_hobbies(hobbies)
        self.upload_picture(picture_path)
        self.fill_address(address)
        self.select_state_and_city(state, city)

    @allure.step("Отправляем форму")
    def submit(self):
        logger.info("Submitting Practice Form")
        self.submit_btn.click()
