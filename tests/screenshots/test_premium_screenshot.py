from typing import Callable

import allure
import pytest
from playwright.sync_api import Page

from pages.premium_page import PremiumPage


@pytest.mark.parametrize(
    "days, snapshot_name",
    [
        (10, "premium_10_days.png"),
        (50, "premium_50_days.png"),
        (200, "premium_200_days.png"),
        (400, "premium_400_days.png"),
    ],
)
@allure.feature("Screenshot tests")
@allure.story("Premium")
@allure.title("Блок расчёта стоимости Premium")
def test_premium_days_screenshot(
    authorized_page: Page,
    premium_disabled,
    assert_snapshot: Callable,
    days: int,
    snapshot_name: str,
):
    premium_page = PremiumPage(authorized_page)

    with allure.step("Открыть страницу Premium"):
        premium_page.open()

    with allure.step(
        f"Ввести количество дней Premium: {days}"
    ):
        premium_page.enter_days(days)

    with allure.step(
        "Дождаться полного появления стоимости за день"
    ):
        premium_page.wait_for_cost_animation()

    with allure.step(
        "Сравнить блок Premium с эталонным изображением"
    ):
        screenshot = premium_page.premium_block.screenshot(
            animations="disabled",
        )

        assert_snapshot(
            screenshot,
            name=snapshot_name,
        )