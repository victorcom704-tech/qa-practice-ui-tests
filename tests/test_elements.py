import pytest
import allure
from playwright.sync_api import expect


# Text Input
@allure.epic("QA Practice")
@allure.feature("Inputs")
@allure.story("Text Input")
@pytest.mark.smoke
@pytest.mark.parametrize(
    "valid_text",
    [
        "ab",
        "a" * 25,
        "Hello_World-123",
    ],
)
def test_text_input_valid(text_input_page, valid_text):
    text_input_page.open()
    text_input_page.enter_and_submit(valid_text)
    expect(text_input_page.result_text).to_have_text(valid_text)


@allure.epic("QA Practice")
@allure.feature("Inputs")
@allure.story("Text Input")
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
def test_text_input_invalid(text_input_page, invalid_text):
    text_input_page.open()
    text_input_page.enter_and_submit(invalid_text)
    expect(text_input_page.error_text).to_be_visible()
    expect(text_input_page.result_text).to_be_hidden()


@allure.epic("QA Practice")
@allure.feature("Inputs")
@allure.story("Text Input")
@pytest.mark.negative
def test_text_input_empty(text_input_page):
    text_input_page.open()
    text_input_page.enter_and_submit("")
    expect(text_input_page.result_text).to_be_hidden()


# Email Field
@allure.epic("QA Practice")
@allure.feature("Inputs")
@allure.story("Email Field")
@pytest.mark.smoke
@pytest.mark.parametrize(
    "valid_email",
    [
        "user@example.com",
        "admin@localhost",
    ],
)
def test_email_input_valid(email_input_page, valid_email):
    email_input_page.open()
    email_input_page.enter_and_submit(valid_email)
    expect(email_input_page.result_text).to_have_text(valid_email)


@allure.epic("QA Practice")
@allure.feature("Inputs")
@allure.story("Email Field")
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
def test_email_input_invalid(email_input_page, invalid_email):
    email_input_page.open()
    email_input_page.enter_and_submit(invalid_email)
    expect(email_input_page.error_text).to_be_visible()
    expect(email_input_page.result_text).to_be_hidden()


@allure.epic("QA Practice")
@allure.feature("Inputs")
@allure.story("Email Field")
@pytest.mark.negative
def test_email_input_empty(email_input_page):
    email_input_page.open()
    email_input_page.enter_and_submit("")
    expect(email_input_page.result_text).to_be_hidden()


# Password Field
@allure.epic("QA Practice")
@allure.feature("Inputs")
@allure.story("Password Field")
@pytest.mark.smoke
@pytest.mark.parametrize(
    "valid_password",
    [
        "Ab1!defg",
        "StrongPass_2026!",
    ],
)
def test_password_input_valid(password_input_page, valid_password):
    password_input_page.open()
    password_input_page.enter_and_submit(valid_password)
    expect(password_input_page.result_text).to_have_text(valid_password)


@allure.epic("QA Practice")
@allure.feature("Inputs")
@allure.story("Password Field")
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
def test_password_input_invalid(password_input_page, invalid_password):
    password_input_page.open()
    password_input_page.enter_and_submit(invalid_password)
    expect(password_input_page.error_text).to_be_visible()
    expect(password_input_page.result_text).to_be_hidden()


@allure.epic("QA Practice")
@allure.feature("Inputs")
@allure.story("Password Field")
@pytest.mark.negative
def test_password_input_empty(password_input_page):
    password_input_page.open()
    password_input_page.enter_and_submit("")
    expect(password_input_page.result_text).to_be_hidden()


# Simple Button
@allure.epic("QA Practice")
@allure.feature("Buttons")
@allure.story("Simple Button")
@pytest.mark.smoke
def test_simple_button(simple_button_page):
    simple_button_page.open()
    expect(simple_button_page.click_btn).to_have_value("Click")
    simple_button_page.press_click_btn()
    expect(simple_button_page.result_text).to_have_text("Submitted")


# Looks Like a Button
@allure.epic("QA Practice")
@allure.feature("Buttons")
@allure.story("Looks Like a Button")
@pytest.mark.smoke
def test_like_a_button(like_a_button_page):
    like_a_button_page.open()
    expect(like_a_button_page.click_btn).to_have_text("Click")
    like_a_button_page.press_click_btn()
    expect(like_a_button_page.result_text).to_have_text("Submitted")


# Disabled Button
@allure.epic("QA Practice")
@allure.feature("Buttons")
@allure.story("Disabled Button")
@pytest.mark.regression
def test_disabled_button_default_and_toggle(disabled_button_page):
    disabled_button_page.open()
    expect(disabled_button_page.submit_btn).to_be_disabled()
    disabled_button_page.select_state("Enabled")
    expect(disabled_button_page.submit_btn).to_be_enabled()
    disabled_button_page.select_state("Disabled")
    expect(disabled_button_page.submit_btn).to_be_disabled()


@allure.epic("QA Practice")
@allure.feature("Buttons")
@allure.story("Disabled Button")
@pytest.mark.smoke
def test_disabled_button_submit(disabled_button_page):
    disabled_button_page.open()
    disabled_button_page.select_state("Enabled")
    disabled_button_page.press_submit_btn()
    expect(disabled_button_page.result_text).to_have_text("Submitted")


@allure.epic("QA Practice")
@allure.feature("Buttons")
@allure.story("Disabled Button")
@pytest.mark.negative
def test_disabled_button_cannot_submit_when_disabled(disabled_button_page):
    disabled_button_page.open()
    expect(disabled_button_page.submit_btn).to_be_disabled()
    disabled_button_page.submit_btn.click(force=True)
    expect(disabled_button_page.result_text).to_be_hidden()


# CheckBoxes
@allure.epic("QA Practice")
@allure.feature("Checkboxes")
@allure.story("Mult Checkbox")
@pytest.mark.regression
def test_checkboxes_ui_requirements(checkboxes_page):
    checkboxes_page.open()
    expect(checkboxes_page.checkboxes).to_have_count(3)
    expect(checkboxes_page.labes).to_have_text(["One", "Two", "Three"])
    expect(checkboxes_page.submit_btn).to_be_enabled()


@allure.epic("QA Practice")
@allure.feature("Checkboxes")
@allure.story("Mult Checkbox")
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
def test_checkboxes_valid_selection(checkboxes_page, selected, expected_result):
    checkboxes_page.open()
    checkboxes_page.select_checkboxes(selected)
    checkboxes_page.press_submit_btn()
    expect(checkboxes_page.result_text).to_have_text(expected_result)


@allure.epic("QA Practice")
@allure.feature("Checkboxes")
@allure.story("Mult Checkbox")
@pytest.mark.negative
def test_checkboxes_empty_submit(checkboxes_page):
    checkboxes_page.open()
    checkboxes_page.press_submit_btn()
    expect(checkboxes_page.result_text).to_be_hidden()
