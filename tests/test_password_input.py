import allure
import pytest
from playwright.sync_api import expect


@allure.epic("QA Practice")
@allure.feature("Inputs")
@allure.story("Password Field")
class TestPasswordInput:
    @pytest.mark.smoke
    @pytest.mark.parametrize(
        "valid_password",
        [
            "Ab1!defg",
            "StrongPass_2026!",
        ],
    )
    def test_password_input_valid(self, password_input_page, valid_password):
        password_input_page.open()
        password_input_page.enter_and_submit(valid_password)
        expect(password_input_page.result_text).to_have_text(valid_password)

    @pytest.mark.negative
    @pytest.mark.regression
    @pytest.mark.parametrize(
        "invalid_password",
        [
            "Ab1!def",
            "ab1!defg",
            "AB1!DEFG",
            "Abc!defg",
            "Ab12defg",
        ],
    )
    def test_password_input_invalid(self, password_input_page, invalid_password):
        password_input_page.open()
        password_input_page.enter_and_submit(invalid_password)
        expect(password_input_page.error_text).to_be_visible()
        expect(password_input_page.result_text).to_be_hidden()

    @pytest.mark.negative
    def test_password_input_empty(self, password_input_page):
        password_input_page.open()
        password_input_page.enter_and_submit("")
        expect(password_input_page.result_text).to_be_hidden()
