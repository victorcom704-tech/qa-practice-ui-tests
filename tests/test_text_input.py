import allure
import pytest
from playwright.sync_api import expect


@allure.epic("QA Practice")
@allure.feature("Inputs")
@allure.story("Text Input")
class TestTextInput:
    @pytest.mark.smoke
    @pytest.mark.parametrize(
        "valid_text",
        [
            "ab",
            "a" * 25,
            "Hello_World-123",
        ],
    )
    def test_text_input_valid(self, text_input_page, valid_text):
        text_input_page.open()
        text_input_page.enter_and_submit(valid_text)
        expect(text_input_page.result_text).to_have_text(valid_text)

    @pytest.mark.negative
    @pytest.mark.regression
    @pytest.mark.parametrize(
        "invalid_text",
        [
            "a",
            "a" * 26,
            "Hello world",
            "Hello!",
            "Привет",
        ],
    )
    def test_text_input_invalid(self, text_input_page, invalid_text):
        text_input_page.open()
        text_input_page.enter_and_submit(invalid_text)
        expect(text_input_page.error_text).to_be_visible()
        expect(text_input_page.result_text).to_be_hidden()

    @pytest.mark.negative
    def test_text_input_empty(self, text_input_page):
        text_input_page.open()
        text_input_page.enter_and_submit("")
        expect(text_input_page.result_text).to_be_hidden()
