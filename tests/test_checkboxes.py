import allure
import pytest
from playwright.sync_api import expect


@allure.epic("QA Practice")
@allure.feature("Checkboxes")
@allure.story("Mult Checkbox")
class TestCheckboxes:
    @pytest.mark.regression
    def test_checkboxes_ui_requirements(self, checkboxes_page):
        checkboxes_page.open()
        expect(checkboxes_page.checkboxes).to_have_count(3)
        expect(checkboxes_page.labes).to_have_text(["One", "Two", "Three"])
        expect(checkboxes_page.submit_btn).to_be_enabled()

    @pytest.mark.smoke
    @pytest.mark.parametrize(
        "selected, expected_result",
        [
            (["One"], "one"),
            (["Two"], "two"),
            (["One", "Three"], "one, three"),
            (["One", "Two", "Three"], "one, two, three"),
        ],
    )
    def test_checkboxes_valid_selection(
        self, checkboxes_page, selected, expected_result
    ):
        checkboxes_page.open()
        checkboxes_page.select_checkboxes(selected)
        checkboxes_page.press_submit_btn()
        expect(checkboxes_page.result_text).to_have_text(expected_result)

    @pytest.mark.negative
    def test_checkboxes_empty_submit(self, checkboxes_page):
        checkboxes_page.open()
        checkboxes_page.press_submit_btn()
        expect(checkboxes_page.result_text).to_be_hidden()
