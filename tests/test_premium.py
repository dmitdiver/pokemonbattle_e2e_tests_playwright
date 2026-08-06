import allure
import pytest
from playwright.sync_api import Page

from pages.payment_page import PaymentPage
from pages.payment_success_page import PaymentSuccessPage
from pages.premium_page import PremiumPage
from pages.three_ds_page import ThreeDSPage


@pytest.mark.ui
@allure.feature("Premium")
@allure.story("Покупка Premium")
@allure.title("Успешная покупка Premium")
def test_buy_premium(
    authorized_page: Page,
    premium_disabled,
):
    """Успешная покупка Premium через UI."""

    page = authorized_page

    with allure.step("Открыть страницу Premium"):
        premium_page = PremiumPage(page)
        premium_page.open()

    with allure.step("Указать количество дней Premium"):
        premium_page.enter_days()

    with allure.step("Перейти к оплате"):
        premium_page.go_to_payment()

    with allure.step("Заполнить данные банковской карты"):
        payment_page = PaymentPage(page)
        payment_page.check_page_opened()
        payment_page.fill_card()

    with allure.step("Подтвердить оплату картой"):
        payment_page.pay()

    with allure.step("Ввести код 3-D Secure"):
        three_ds_page = ThreeDSPage(page)
        three_ds_page.check_page_opened()
        three_ds_page.enter_code()

    with allure.step("Подтвердить 3-D Secure"):
        three_ds_page.confirm_payment()

    with allure.step("Проверить успешную покупку Premium"):
        success_page = PaymentSuccessPage(page)
        success_page.check_page_opened()
        success_page.check_success_message()