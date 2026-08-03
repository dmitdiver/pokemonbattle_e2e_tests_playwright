from typing import Callable

import allure
import pytest
from playwright.sync_api import Page

from data.test_data import (
    CARD_ACTUAL,
    CARD_CVV,
    CARD_NAME,
    INVALID_CARD_ACTUAL,
    INVALID_CARD_NUMBER,
    SCREENSHOT_CARD_NUMBER,
)
from pages.payment_page import PaymentPage
from pages.premium_page import PremiumPage


@pytest.fixture
def payment_page(
    authorized_page: Page,
) -> PaymentPage:
    """Открывает страницу оплаты Premium."""

    premium_page = PremiumPage(authorized_page)

    premium_page.open()
    premium_page.enter_days(11)
    premium_page.go_to_payment()

    page = PaymentPage(authorized_page)
    page.check_page_opened()
    page.wait_until_form_is_ready()

    return page


@allure.feature("Screenshot tests")
@allure.story("Payment form")
@allure.title("Пустая форма оплаты")
def test_empty_payment_form_screenshot(
    payment_page: PaymentPage,
    assert_snapshot: Callable,
):
    with allure.step("Дождаться стабильного состояния формы"):
        payment_page.stabilize_form()

    with allure.step(
        "Сравнить пустую форму оплаты с эталоном"
    ):
        screenshot = payment_page.payment_form.screenshot(
            animations="disabled",
        )

        assert_snapshot(
            screenshot,
            name="payment_form_empty.png",
        )


@allure.feature("Screenshot tests")
@allure.story("Payment form")
@allure.title("Заполненная форма оплаты")
def test_filled_payment_form_screenshot(
    payment_page: PaymentPage,
    assert_snapshot: Callable,
):
    with allure.step("Заполнить данные карты"):
        payment_page.fill_card(
            card_number=SCREENSHOT_CARD_NUMBER,
            card_expiry=CARD_ACTUAL,
            card_cvv=CARD_CVV,
            card_name=CARD_NAME,
        )

    with allure.step(
        "Дождаться корректного состояния формы"
    ):
        payment_page.check_card_number_error_hidden()
        payment_page.check_card_expiry_error_hidden()
        payment_page.stabilize_form()

    with allure.step(
        "Сравнить заполненную форму с эталоном"
    ):
        screenshot = payment_page.payment_form.screenshot(
            animations="disabled",
        )

        assert_snapshot(
            screenshot,
            name="payment_form_filled.png",
        )


@allure.feature("Screenshot tests")
@allure.story("Payment form validation")
@allure.title("Ошибка при неверном номере карты")
def test_invalid_card_number_screenshot(
    payment_page: PaymentPage,
    assert_snapshot: Callable,
):
    with allure.step("Ввести неверный номер карты"):
        payment_page.fill_card_number(
            INVALID_CARD_NUMBER
        )

    with allure.step(
        "Дождаться отображения ошибки номера карты"
    ):
        payment_page.check_card_number_error_visible()
        payment_page.check_card_expiry_error_hidden()
        payment_page.stabilize_form()

    with allure.step(
        "Сравнить форму с ошибкой номера карты"
    ):
        screenshot = payment_page.payment_form.screenshot(
            animations="disabled",
        )

        assert_snapshot(
            screenshot,
            name="payment_form_invalid_number.png",
        )


@allure.feature("Screenshot tests")
@allure.story("Payment form validation")
@allure.title("Ошибка при неверном сроке карты")
def test_invalid_card_expiry_screenshot(
    payment_page: PaymentPage,
    assert_snapshot: Callable,
):
    with allure.step("Заполнить корректный номер карты"):
        payment_page.fill_card_number(
            SCREENSHOT_CARD_NUMBER
        )
        payment_page.check_card_number_error_hidden()

    with allure.step("Ввести неверный срок карты"):
        payment_page.fill_card_expiry(
            INVALID_CARD_ACTUAL
        )

    with allure.step(
        "Дождаться отображения ошибки срока карты"
    ):
        payment_page.check_card_expiry_error_visible()
        payment_page.check_card_number_error_hidden()

    with allure.step(
        "Сравнить сообщение об ошибке срока карты с эталоном"
    ):
        screenshot = payment_page.card_expiry_error.screenshot(
            animations="disabled",
        )

        assert_snapshot(
            screenshot,
            name="card_expiry_error.png",
        )