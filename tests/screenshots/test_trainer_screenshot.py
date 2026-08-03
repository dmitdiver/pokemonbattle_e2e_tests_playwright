from typing import Callable

import allure

from pages.trainer_page import TrainerPage

from playwright.sync_api import Page, expect

from data.test_data import TRAINER_ID


@allure.feature("Screenshot tests")
@allure.story("Trainer")
@allure.title("Карточка характеристик тренера")
def test_trainer_stats_screenshot(
    authorized_page: Page,
    assert_snapshot: Callable,
):
    trainer_page = TrainerPage(authorized_page)

    with allure.step("Открыть страницу тренеров"):
        trainer_page.open()
        trainer_page.check_page_opened()

    with allure.step("Открыть профиль тренера"):
        trainer_page.open_profile()
        trainer_page.check_profile_opened()

    with allure.step("Дождаться загрузки данных тренера"):
        expect(trainer_page.trainer_stats).to_contain_text(
            TRAINER_ID,
            timeout=15_000,
        )

    with allure.step("Отключить анимации интерфейса"):
        authorized_page.add_style_tag(
            content="""
            *,
            *::before,
            *::after {
                animation: none !important;
                transition: none !important;
                caret-color: transparent !important;
            }
            """
        )

    with allure.step("Скрыть часто изменяющиеся элементы"):
        trainer_page.pokemon_stats.evaluate(
            "(element) => element.style.visibility = 'hidden'"
        )
        trainer_page.level_stats.evaluate(
            "(element) => element.style.visibility = 'hidden'"
        )
        trainer_page.achievements.evaluate(
            "(element) => element.style.visibility = 'hidden'"
        )
        trainer_page.trainer_id_copy_icon.evaluate(
            "(element) => element.style.visibility = 'hidden'"
        )

        for slider in trainer_page.sliders.all():
            slider.evaluate(
                "(element) => element.style.visibility = 'hidden'"
            )

    with allure.step(
        "Сравнить карточку характеристик с эталонным изображением"
    ):
        screenshot = trainer_page.trainer_stats.screenshot(
            animations="disabled",
        )

        assert_snapshot(
            screenshot,
            name="trainer_stats.png",
        )