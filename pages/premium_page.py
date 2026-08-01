from playwright.sync_api import Page, expect

from data.test_data import BASE_URL, PREMIUM_DAYS
from pages.base_page import BasePage


class PremiumPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.days_input = page.locator(
            ".k_input_premium input"
        )
        self.payment_button = page.get_by_role(
            "button",
            name="Перейти к оплате",
        )

    def open(self) -> None:
        super().open(f"{BASE_URL}/premium")
        expect(self.page).to_have_url(
            f"{BASE_URL}/premium"
        )

    def enter_days(
        self,
        days: int = PREMIUM_DAYS,
    ) -> None:
        expect(self.days_input).to_be_visible()
        self.days_input.fill(str(days))

    def go_to_payment(self) -> None:
        expect(self.payment_button).to_be_enabled()
        self.payment_button.click()

        expect(self.page).to_have_url(
            f"{BASE_URL}/payment/0",
            timeout=15_000,
        )