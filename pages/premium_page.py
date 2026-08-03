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

        self.premium_block = page.locator(
            ".k_no_premium"
        )

        self.premium_cost = page.locator(
            ".k_skidka_premium"
        )

    def open(self) -> None:
        super().open(f"{BASE_URL}/premium")

        expect(self.page).to_have_url(
            f"{BASE_URL}/premium",
            timeout=15_000,
        )

    def enter_days(
        self,
        days: int = PREMIUM_DAYS,
    ) -> None:
        expect(self.days_input).to_be_visible()

        self.days_input.fill(str(days))

    def wait_for_cost_animation(self) -> None:
        """Ждёт завершения расчёта стоимости Premium."""

        expect(self.premium_block).not_to_contain_text(
            "К оплате 0 ₽",
            timeout=15_000,
        )

        self.page.wait_for_function(
            "() => document.fonts.status === 'loaded'"
        )

        self.page.wait_for_timeout(500)

    def go_to_payment(self) -> None:
        expect(self.payment_button).to_be_enabled()

        self.payment_button.click()

        expect(self.page).to_have_url(
            f"{BASE_URL}/payment/0",
            timeout=15_000,
        )
