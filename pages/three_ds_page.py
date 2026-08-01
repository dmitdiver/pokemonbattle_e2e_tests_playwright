import re

from playwright.sync_api import Page, expect

from data.test_data import BASE_URL, THREE_DS_CODE
from pages.base_page import BasePage


class ThreeDSPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.code_input = page.get_by_placeholder("00000")
        self.confirm_button = page.get_by_role(
            "button",
            name="Оплатить",
        )

    def check_page_opened(self) -> None:
        """Проверяет открытие страницы 3-D Secure."""

        expect(self.page).to_have_url(
            f"{BASE_URL}/payment_3ds",
            timeout=15_000,
        )

    def enter_code(
        self,
        code: str = THREE_DS_CODE,
    ) -> None:
        """Вводит код подтверждения 3-D Secure."""

        expect(self.code_input).to_be_visible()

        self.code_input.click()
        self.code_input.press_sequentially(
            code,
            delay=150,
        )

        expect(self.code_input).to_have_value(code)

    def confirm_payment(self) -> None:
        """Подтверждает оплату."""

        expect(self.confirm_button).not_to_have_class(
            re.compile(r".*disable.*"),
            timeout=15_000,
        )
        expect(self.confirm_button).to_be_enabled(
            timeout=15_000,
        )

        self.confirm_button.click()