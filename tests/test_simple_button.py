import allure
import pytest
from playwright.sync_api import expect


@allure.epic("QA Practice")
@allure.feature("Buttons")
@allure.story("Simple Button")
class TestSimpleButton:
    @pytest.mark.smoke
    def test_simple_button(self, simple_button_page):
        simple_button_page.open()
        expect(simple_button_page.click_btn).to_have_value("Click")
        simple_button_page.press_click_btn()
        expect(simple_button_page.result_text).to_have_text("Submitted")
