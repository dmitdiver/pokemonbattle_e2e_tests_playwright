import re

from playwright.sync_api import Page, expect

from data.test_data import (
    BASE_URL,
    CARD_ACTUAL,
    CARD_CVV,
    CARD_NAME,
    CARD_NUMBER,
    PREMIUM_DAYS,
    THREE_DS_CODE,
)


def test_buy_premium(
    authorized_page: Page,
    premium_disabled,
):
    """Успешная покупка Premium через UI."""

    page = authorized_page

    # Открываем страницу Premium
    page.goto(f"{BASE_URL}/premium")
    expect(page).to_have_url(f"{BASE_URL}/premium")

    # Вводим количество дней
    days_input = page.locator(".k_input_premium input")

    expect(days_input).to_be_visible()
    days_input.fill(str(PREMIUM_DAYS))

    # Переходим к оплате
    payment_button = page.get_by_role(
        "button",
        name="Перейти к оплате",
    )

    expect(payment_button).to_be_enabled()
    payment_button.click()

    expect(page).to_have_url(
        f"{BASE_URL}/payment/0",
        timeout=15_000,
    )

    # Находим поля банковской карты
    card_number_input = page.locator(
        "#root > div > div > main > form > div > "
        "div:nth-child(2) > input"
    )

    card_expiry_input = page.locator(
        "#root > div > div > main > form > div > "
        "div.payment_form_card_form_inputs > "
        "div:nth-child(1) > input"
    )

    card_cvv_input = page.locator(
        "#root > div > div > main > form > div > "
        "div.payment_form_card_form_inputs > "
        "div:nth-child(2) > input"
    )

    card_name_input = page.locator(
        "#root > div > div > main > form > div > "
        "div.payment_form_card_form_input"
        ".payment_form_card_form_input_last > input"
    )

    expect(card_number_input).to_be_visible()
    expect(card_expiry_input).to_be_visible()
    expect(card_cvv_input).to_be_visible()
    expect(card_name_input).to_be_visible()

    # Вводим данные карты посимвольно,
    # чтобы сработала клиентская валидация
    card_number_input.click()
    card_number_input.press_sequentially(
        CARD_NUMBER,
        delay=100,
    )

    card_expiry_input.click()
    card_expiry_input.press_sequentially(
        CARD_ACTUAL,
        delay=100,
    )

    card_cvv_input.click()
    card_cvv_input.press_sequentially(
        CARD_CVV,
        delay=100,
    )

    card_name_input.click()
    card_name_input.press_sequentially(
        CARD_NAME,
        delay=100,
    )

    # Убираем фокус с последнего поля,
    # чтобы форма завершила валидацию
    card_name_input.press("Tab")

    # Нажимаем первую кнопку оплаты
    pay_button = page.get_by_role(
        "button",
        name="Оплатить",
    )

    expect(pay_button).to_be_enabled(timeout=15_000)
    expect(pay_button).not_to_have_class(
        re.compile(r".*disable.*"),
        timeout=15_000,
    )

    pay_button.click()

    expect(page).to_have_url(
        f"{BASE_URL}/payment_3ds",
        timeout=15_000,
    )

    # Вводим код 3-D Secure посимвольно
    three_ds_input = page.get_by_placeholder("00000")

    expect(three_ds_input).to_be_visible()

    three_ds_input.click()
    three_ds_input.press_sequentially(
        THREE_DS_CODE,
        delay=150,
    )

    # Проверяем, что код действительно введён
    expect(three_ds_input).to_have_value(
        THREE_DS_CODE,
    )

    # Нажимаем кнопку подтверждения оплаты
    confirm_button = page.get_by_role(
        "button",
        name="Оплатить",
    )

    expect(confirm_button).not_to_have_class(
        re.compile(r".*disable.*"),
        timeout=15_000,
    )

    expect(confirm_button).to_be_enabled(
        timeout=15_000,
    )

    confirm_button.click()

    # Проверяем успешную покупку
    expect(page).to_have_url(
        f"{BASE_URL}/payment_success",
        timeout=15_000,
    )

    expect(
        page.get_by_text(
            "Покупка прошла успешно",
            exact=True,
        )
    ).to_be_visible()