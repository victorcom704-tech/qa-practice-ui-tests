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
        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        self.email.fill(email)
        self.page.get_by_label(gender, exact=True).check()
        self.mobile.fill(mobile)

        self.date_of_birth.click()
        self.page.get_by_text(day, exact=True).click()

        self.subjects.fill(subject)
        self.page.get_by_text(subject, exact=True).click()

        for hobby in hobbies:
            self.page.get_by_label(hobby, exact=True).check()
        self.picture.set_input_files(picture_path)
        self.current_address.fill(address)

        self.state.click()
        self.page.get_by_text(state, exact=True).last.click()
        self.city.click()
        self.page.get_by_text(city, exact=True).last.click()

    @allure.step("Отправляем форму")
    def submit(self):
        logger.info("Submitting Practice Form")
        self.submit_btn.click()
