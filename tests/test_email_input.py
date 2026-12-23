import allure
import pytest
from playwright.sync_api import expect


@allure.epic("QA Practice")
@allure.feature("Inputs")
@allure.story("Email Field")
class TestEmailInput:
    @pytest.mark.smoke
    @pytest.mark.parametrize(
        "valid_email",
        [
            "user@example.com",
            "admin@localhost",
        ],
    )
    def test_email_input_valid(self, email_input_page, valid_email):
        email_input_page.open()
        email_input_page.enter_and_submit(valid_email)
        expect(email_input_page.result_text).to_have_text(valid_email)

    @pytest.mark.negative
    @pytest.mark.regression
    @pytest.mark.parametrize(
        "invalid_email",
        [
            "plainaddress",
            "user@",
            "@example.com",
            "user@domain",
        ],
    )
    def test_email_input_invalid(self, email_input_page, invalid_email):
        email_input_page.open()
        email_input_page.enter_and_submit(invalid_email)
        expect(email_input_page.error_text).to_be_visible()
        expect(email_input_page.result_text).to_be_hidden()

    @pytest.mark.negative
    def test_email_input_empty(self, email_input_page):
        email_input_page.open()
        email_input_page.enter_and_submit("")
        expect(email_input_page.result_text).to_be_hidden()
