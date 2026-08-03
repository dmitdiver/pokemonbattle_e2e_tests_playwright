import re

from playwright.sync_api import Page, expect

from data.test_data import (
    BASE_URL,
    CARD_ACTUAL,
    CARD_CVV,
    CARD_NAME,
    CARD_NUMBER,
)
from pages.base_page import BasePage


class PaymentPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.card_number_input = page.locator(
            "#root > div > div > main > form > div > "
            "div:nth-child(2) > input"
        )

        self.card_expiry_input = page.locator(
            "#root > div > div > main > form > div > "
            "div.payment_form_card_form_inputs > "
            "div:nth-child(1) > input"
        )

        self.card_cvv_input = page.locator(
            "#root > div > div > main > form > div > "
            "div.payment_form_card_form_inputs > "
            "div:nth-child(2) > input"
        )

        self.card_name_input = page.locator(
            "#root > div > div > main > form > div > "
            "div.payment_form_card_form_input"
            ".payment_form_card_form_input_last > input"
        )

        self.payment_form = self.card_number_input.locator(
            "xpath=ancestor::form[1]"
        )

        self.pay_button = page.get_by_role(
            "button",
            name="Оплатить",
        )

        self.card_number_error = self.card_number_input.locator(
            "xpath=following-sibling::span"
            "[contains(@class, 'style_1_base_input_error')]"
        )

        self.card_expiry_error = self.card_expiry_input.locator(
            "xpath=following-sibling::span"
            "[contains(@class, 'style_1_base_input_error')]"
        )

    def check_page_opened(self) -> None:
        """Проверяет открытие страницы оплаты."""

        expect(self.page).to_have_url(
            f"{BASE_URL}/payment/0",
            timeout=15_000,
        )

    def wait_until_form_is_ready(self) -> None:
        """Ждёт полной загрузки формы оплаты."""

        expect(self.payment_form).to_be_visible()
        expect(self.card_number_input).to_be_visible()
        expect(self.card_expiry_input).to_be_visible()
        expect(self.card_cvv_input).to_be_visible()
        expect(self.card_name_input).to_be_visible()

    def fill_card(
        self,
        card_number: str = CARD_NUMBER,
        card_expiry: str = CARD_ACTUAL,
        card_cvv: str = CARD_CVV,
        card_name: str = CARD_NAME,
    ) -> None:
        """Заполняет реквизиты банковской карты."""

        self.wait_until_form_is_ready()

        self.fill_card_number(card_number)

        self.card_expiry_input.click()
        self.card_expiry_input.clear()
        self.card_expiry_input.press_sequentially(
            card_expiry,
            delay=100,
        )

        self.card_cvv_input.click()
        self.card_cvv_input.clear()
        self.card_cvv_input.press_sequentially(
            card_cvv,
            delay=100,
        )

        self.card_name_input.click()
        self.card_name_input.clear()
        self.card_name_input.press_sequentially(
            card_name,
            delay=100,
        )

        self.card_name_input.press("Tab")

    def fill_card_number(self, card_number: str) -> None:
        """Вводит номер карты и запускает валидацию."""

        expect(self.card_number_input).to_be_visible()

        self.card_number_input.click()
        self.card_number_input.clear()
        self.card_number_input.press_sequentially(
            card_number,
            delay=100,
        )
        self.card_number_input.press("Tab")

    def fill_card_expiry(self, card_expiry: str) -> None:
        """Вводит срок действия карты и запускает валидацию."""

        expect(self.card_expiry_input).to_be_visible()

        self.card_expiry_input.click()
        self.card_expiry_input.clear()
        self.card_expiry_input.press_sequentially(
            card_expiry,
            delay=100,
        )
        self.card_expiry_input.press("Tab")

    def check_card_number_error_visible(self) -> None:
        """Проверяет отображение ошибки номера карты."""

        expect(self.card_number_error).to_have_text(
            "Неверный номер карты",
            timeout=15_000,
        )
        expect(self.card_number_error).to_be_visible(
            timeout=15_000,
        )

    def check_card_number_error_hidden(self) -> None:
        """Проверяет, что ошибка номера карты скрыта."""

        expect(self.card_number_error).to_be_hidden(
            timeout=15_000,
        )

    def check_card_expiry_error_visible(self) -> None:
        """Проверяет отображение ошибки срока карты."""

        expect(self.card_expiry_error).to_have_text(
            "Неверный срок",
            timeout=15_000,
        )
        expect(self.card_expiry_error).to_be_visible(
            timeout=15_000,
        )

    def check_card_expiry_error_hidden(self) -> None:
        """Проверяет, что ошибка срока карты скрыта."""

        expect(self.card_expiry_error).to_be_hidden(
            timeout=15_000,
        )

    def stabilize_form(self) -> None:
        """Ждёт завершения отрисовки формы."""

        self.page.wait_for_function(
            "() => document.fonts.status === 'loaded'"
        )
        self.page.wait_for_timeout(1_000)

    def pay(self) -> None:
        """Подтверждает введённые реквизиты карты."""

        expect(self.pay_button).to_be_enabled(
            timeout=15_000,
        )
        expect(self.pay_button).not_to_have_class(
            re.compile(r".*disable.*"),
            timeout=15_000,
        )

        self.pay_button.click()

        expect(self.page).to_have_url(
            f"{BASE_URL}/payment_3ds",
            timeout=15_000,
        )