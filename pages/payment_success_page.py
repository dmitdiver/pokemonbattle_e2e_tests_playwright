from playwright.sync_api import Page, expect

from data.test_data import BASE_URL
from pages.base_page import BasePage


class PaymentSuccessPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.success_message = page.get_by_text(
            "Покупка прошла успешно",
            exact=True,
        )

    def check_page_opened(self) -> None:
        """Проверяет открытие страницы успешной оплаты."""

        expect(self.page).to_have_url(
            f"{BASE_URL}/payment_success",
            timeout=15_000,
        )

    def check_success_message(self) -> None:
        """Проверяет сообщение об успешной покупке."""

        expect(self.success_message).to_be_visible()