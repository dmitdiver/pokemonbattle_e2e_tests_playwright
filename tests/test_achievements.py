from playwright.sync_api import Page, expect

from data.test_data import (
    ACHIEVEMENT_NAME,
    BASE_URL,
    TRAINER_ID,
)


def test_beginning_of_a_great_journey_achievement_state(
    authorized_page: Page,
):
    """Проверка ачивки «Начало большого пути»."""

    page = authorized_page

    page.goto(f"{BASE_URL}/trainer/{TRAINER_ID}")

    expect(page).to_have_url(
        f"{BASE_URL}/trainer/{TRAINER_ID}"
    )

    achievement = page.locator("#beginning")

    expect(achievement).to_be_visible()

    achievement.hover()

    popup = page.locator("#achievements-popup-content")
    popup_title = popup.locator(
        ".achievements_popup_content_title"
    )

    expect(popup).to_be_visible()
    expect(popup_title).to_have_text(ACHIEVEMENT_NAME)