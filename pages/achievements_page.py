from playwright.sync_api import Page, expect

from data.test_data import (
    ACHIEVEMENT_NAME,
    BASE_URL,
    TRAINER_ID,
)
from pages.base_page import BasePage


class AchievementsPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.achievement = page.locator("#beginning")
        self.popup = page.locator(
            "#achievements-popup-content"
        )
        self.popup_title = self.popup.locator(
            ".achievements_popup_content_title"
        )

    def open(self) -> None:
        """Открывает страницу профиля тренера."""

        super().open(
            f"{BASE_URL}/trainer/{TRAINER_ID}"
        )

    def check_page_opened(self) -> None:
        """Проверяет открытие профиля тренера."""

        expect(self.page).to_have_url(
            f"{BASE_URL}/trainer/{TRAINER_ID}"
        )

    def hover_beginning_achievement(self) -> None:
        """Наводит курсор на ачивку «Начало большого пути»."""

        expect(self.achievement).to_be_visible()
        self.achievement.hover()

    def check_achievement_popup(
        self,
        achievement_name: str = ACHIEVEMENT_NAME,
    ) -> None:
        """Проверяет всплывающее окно ачивки."""

        expect(self.popup).to_be_visible()
        expect(self.popup_title).to_have_text(
            achievement_name
        )