import allure
import pytest
from playwright.sync_api import expect


@allure.epic("QA Practice")
@allure.feature("Buttons")
@allure.story("Disabled Button")
class TestDisabledButton:
    @pytest.mark.regression
    def test_disabled_button_default_and_toggle(self, disabled_button_page):
        disabled_button_page.open()
        expect(disabled_button_page.submit_btn).to_be_disabled()
        disabled_button_page.select_state("Enabled")
        expect(disabled_button_page.submit_btn).to_be_enabled()
        disabled_button_page.select_state("Disabled")
        expect(disabled_button_page.submit_btn).to_be_disabled()

    @pytest.mark.smoke
    def test_disabled_button_submit(self, disabled_button_page):
        disabled_button_page.open()
        disabled_button_page.select_state("Enabled")
        disabled_button_page.press_submit_btn()
        expect(disabled_button_page.result_text).to_have_text("Submitted")

    @pytest.mark.negative
    def test_disabled_button_cannot_submit_when_disabled(self, disabled_button_page):
        disabled_button_page.open()
        expect(disabled_button_page.submit_btn).to_be_disabled()
        disabled_button_page.submit_btn.click(force=True)
        expect(disabled_button_page.result_text).to_be_hidden()
