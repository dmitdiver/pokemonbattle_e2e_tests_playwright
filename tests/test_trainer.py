import allure
import pytest
from playwright.sync_api import Page

from pages.trainer_page import TrainerPage


@pytest.mark.ui
@allure.feature("Trainer")
@allure.story("Страница тренера")
@allure.title("Открытие страницы тренеров")
def test_open_trainer_page_from_main(
    authorized_page: Page,
):
    trainer_page = TrainerPage(authorized_page)

    with allure.step("Открыть страницу тренеров"):
        trainer_page.open()

    with allure.step("Проверить, что страница открылась"):
        trainer_page.check_page_opened()


@pytest.mark.ui
@allure.feature("Trainer")
@allure.story("Страница тренера")
@allure.title("Открытие профиля тренера")
def test_open_trainer_profile_from_trainers_page(
    authorized_page: Page,
):
    trainer_page = TrainerPage(authorized_page)

    with allure.step("Открыть страницу тренеров"):
        trainer_page.open()

    with allure.step("Открыть профиль тренера"):
        trainer_page.open_profile()

    with allure.step("Проверить страницу профиля"):
        trainer_page.check_profile_opened()