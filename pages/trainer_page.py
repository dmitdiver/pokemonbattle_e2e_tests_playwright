import re

from playwright.sync_api import Page, expect

from data.test_data import BASE_URL, TRAINER_ID
from pages.base_page import BasePage


class TrainerPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.trainers_link = page.locator(
            'a[href="/trainers"]:visible'
        )

        self.profile_link = page.get_by_role(
            "link",
            name=re.compile(rf"ID\s*{TRAINER_ID}"),
        )

    def open(self) -> None:
        """Переходит с главной страницы в раздел тренеров."""

        self.trainers_link.click()

    def check_page_opened(self) -> None:
        """Проверяет открытие списка тренеров."""

        expect(self.page).to_have_url(
            f"{BASE_URL}/trainers"
        )

    def open_profile(self) -> None:
        """Открывает профиль текущего тренера."""

        expect(self.profile_link).to_be_visible()
        self.profile_link.click()

    def check_profile_opened(self) -> None:
        """Проверяет открытие профиля тренера."""

        expect(self.page).to_have_url(
            re.compile(
                rf".*/trainer/{TRAINER_ID}/?$"
            )
        )

    @property
    def trainer_stats(self):
        return self.page.locator(
            ".single_page_body_content_inner_box"
        )

    @property
    def achievements(self):
        return self.page.locator(".achievements")

    @property
    def sliders(self):
        return self.page.locator(
            ".single_page_body_content_inner_top_list_attr_one_slide"
        )

    @property
    def pokemon_stats(self):
        return self.page.locator(
            '//span[text()="Покеболы"]/following-sibling::*'
        ).first

    @property
    def level_stats(self):
        return self.page.locator(
            '//span[text()="Уровень"]/following-sibling::*'
        ).first

    @property
    def trainer_id_copy_icon(self):
        return self.page.locator(
            '//span[text()="ID тренера"]/following-sibling::*'
        ).last