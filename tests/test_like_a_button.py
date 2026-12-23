import allure
import pytest
from playwright.sync_api import expect


@allure.epic("QA Practice")
@allure.feature("Buttons")
@allure.story("Looks Like a Button")
class TestLikeAButton:
    @pytest.mark.smoke
    def test_like_a_button(self, like_a_button_page):
        like_a_button_page.open()
        expect(like_a_button_page.click_btn).to_have_text("Click")
        like_a_button_page.press_click_btn()
        expect(like_a_button_page.result_text).to_have_text("Submitted")
