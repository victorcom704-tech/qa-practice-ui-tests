import os
from datetime import datetime
import allure
import pytest
from playwright.sync_api import Page
from pages.elements_page import (
    TextInputPage,
    EmailInputPage,
    PasswordInputPage,
    SimpleButtonPage,
    LikeAButtonPage,
    DisabledButtonPage,
    CheckboxesPage,
)
from pages.practice_form_page import PracticeFormPage


@pytest.fixture
def text_input_page(page: Page):
    return TextInputPage(page)


@pytest.fixture
def email_input_page(page: Page):
    return EmailInputPage(page)


@pytest.fixture
def password_input_page(page: Page):
    return PasswordInputPage(page)


@pytest.fixture
def simple_button_page(page: Page):
    return SimpleButtonPage(page)


@pytest.fixture
def like_a_button_page(page: Page):
    return LikeAButtonPage(page)


@pytest.fixture
def disabled_button_page(page: Page):
    return DisabledButtonPage(page)


@pytest.fixture
def checkboxes_page(page: Page):
    return CheckboxesPage(page)


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        page = item.funcargs.get("page")
        if page:
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            safe_test_name = (
                item.name.replace("[", "_")
                .replace("]", "")
                .replace("/", "_")
                .replace(":", "_")
            )
            folder = f"screenshots/{timestamp}_{safe_test_name}"
            os.makedirs(folder, exist_ok=True)
            screenshot_path = f"{folder}/FAILED_{safe_test_name}.png"
            page.screenshot(path=screenshot_path)
            allure.attach.file(
                screenshot_path,
                name="Screenshot on failure",
                attachment_type=allure.attachment_type.PNG,
            )


@pytest.fixture
def practice_form_page(page: Page):
    return PracticeFormPage(page)
