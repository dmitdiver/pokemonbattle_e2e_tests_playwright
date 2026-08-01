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

        self.pay_button = page.get_by_role(
            "button",
            name="Оплатить",
        )

    def check_page_opened(self) -> None:
        """Проверяет открытие страницы оплаты."""

        expect(self.page).to_have_url(
            f"{BASE_URL}/payment/0",
            timeout=15_000,
        )

    def fill_card(
        self,
        card_number: str = CARD_NUMBER,
        card_expiry: str = CARD_ACTUAL,
        card_cvv: str = CARD_CVV,
        card_name: str = CARD_NAME,
    ) -> None:
        """Заполняет реквизиты банковской карты."""

        expect(self.card_number_input).to_be_visible()
        expect(self.card_expiry_input).to_be_visible()
        expect(self.card_cvv_input).to_be_visible()
        expect(self.card_name_input).to_be_visible()

        self.card_number_input.click()
        self.card_number_input.press_sequentially(
            card_number,
            delay=100,
        )

        self.card_expiry_input.click()
        self.card_expiry_input.press_sequentially(
            card_expiry,
            delay=100,
        )

        self.card_cvv_input.click()
        self.card_cvv_input.press_sequentially(
            card_cvv,
            delay=100,
        )

        self.card_name_input.click()
        self.card_name_input.press_sequentially(
            card_name,
            delay=100,
        )

        # Убираем фокус, чтобы завершилась валидация формы
        self.card_name_input.press("Tab")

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