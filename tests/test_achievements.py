import allure
from playwright.sync_api import Page

from pages.achievements_page import AchievementsPage


@allure.feature("Achievements")
@allure.story("Состояние достижений")
@allure.title(
    "Проверка ачивки «Начало большого пути»"
)
def test_beginning_of_a_great_journey_achievement_state(
    authorized_page: Page,
):
    """Проверка ачивки «Начало большого пути»."""

    achievements_page = AchievementsPage(
        authorized_page
    )

    with allure.step(
        "Открыть страницу профиля тренера"
    ):
        achievements_page.open()
        achievements_page.check_page_opened()

    with allure.step(
        "Навести курсор на ачивку "
        "«Начало большого пути»"
    ):
        achievements_page.hover_beginning_achievement()

    with allure.step(
        "Проверить название ачивки "
        "во всплывающем окне"
    ):
        achievements_page.check_achievement_popup()