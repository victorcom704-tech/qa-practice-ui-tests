import allure
import pytest
from playwright.sync_api import expect


@allure.epic("QA Practice")
@allure.feature("Forms")
@allure.story("Practice Form")
class TestPracticeForm:
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.smoke
    def test_practice_form_full_submit(self, practice_form_page, tmp_path):
        test_image = tmp_path / "avatar.png"
        test_image.write_bytes(b"\x89PNG\r\n\x1a\n")

        practice_form_page.open()
        practice_form_page.fill_form(
            first_name="Ivan",
            last_name="Petrov",
            email="ivan.petrov@example.com",
            gender="Male",
            mobile="1234567890",
            day="15",
            subject="Maths",
            hobbies=["Sports", "Reading", "Music"],
            picture_path=str(test_image),
            address="Brest, Sovetskaya str. 10",
            state="NCR",
            city="Delhi",
        )
        practice_form_page.submit()

        screenshot_path = practice_form_page.make_screenshot("practice_form_submitted")
        allure.attach.file(
            screenshot_path,
            name="Submitted Form",
            attachment_type=allure.attachment_type.PNG,
        )

        expect(practice_form_page.modal_title).to_have_text(
            "Thanks for submitting the form"
        )
        expect(practice_form_page.modal_table).to_contain_text("Ivan Petrov")
        expect(practice_form_page.modal_table).to_contain_text(
            "ivan.petrov@example.com"
        )
        expect(practice_form_page.modal_table).to_contain_text("Male")
        expect(practice_form_page.modal_table).to_contain_text("1234567890")
        expect(practice_form_page.modal_table).to_contain_text("2026-12-15")
        expect(practice_form_page.modal_table).to_contain_text("Maths")
        expect(practice_form_page.modal_table).to_contain_text("Sports, Reading, Music")
        expect(practice_form_page.modal_table).to_contain_text("avatar.png")
        expect(practice_form_page.modal_table).to_contain_text(
            "Brest, Sovetskaya str. 10"
        )
        expect(practice_form_page.modal_table).to_contain_text("NCR")

    @pytest.mark.regression
    def test_practice_form_only_required_fields(self, practice_form_page):
        practice_form_page.open()
        practice_form_page.first_name.fill("Ivan")
        practice_form_page.last_name.fill("Petrov")
        practice_form_page.page.get_by_label("Male", exact=True).check()
        practice_form_page.mobile.fill("1234567890")
        practice_form_page.submit()

        expect(practice_form_page.modal_title).to_have_text(
            "Thanks for submitting the form"
        )
        expect(practice_form_page.modal_table).to_contain_text("Ivan Petrov")
        expect(practice_form_page.modal_table).to_contain_text("Male")
        expect(practice_form_page.modal_table).to_contain_text("1234567890")
        expect(practice_form_page.modal_table).to_contain_text("Not provided")

    @pytest.mark.negative
    def test_practice_form_empty_submit(self, practice_form_page):
        practice_form_page.open()
        practice_form_page.submit()
        expect(practice_form_page.modal_title).to_be_hidden()

    @pytest.mark.negative
    def test_practice_form_invalid_email_and_mobile(self, practice_form_page):
        practice_form_page.open()
        practice_form_page.first_name.fill("Ivan")
        practice_form_page.last_name.fill("Petrov")
        practice_form_page.email.fill("ivan@gmail")
        practice_form_page.page.get_by_label("Male", exact=True).check()
        practice_form_page.mobile.fill("12345")
        practice_form_page.submit()

        expect(practice_form_page.email_error).to_be_visible()
        expect(practice_form_page.mobile_error).to_be_visible()
        expect(practice_form_page.modal_title).to_be_hidden()

    @allure.issue(
        "BUG-01", name="First Name and Last Name accept digits and special characters"
    )
    @pytest.mark.negative
    @pytest.mark.xfail(
        reason="Bug: First Name and Last Name accept digits and special characters"
    )
    def test_practice_form_name_accepts_only_letter(self, practice_form_page):
        practice_form_page.open()
        practice_form_page.first_name.fill("12345!@#")
        practice_form_page.last_name.fill("67890$%^")
        practice_form_page.page.get_by_label("Male", exact=True).check()
        practice_form_page.mobile.fill("1234567890")
        practice_form_page.submit()

        expect(practice_form_page.modal_title).to_be_hidden()
