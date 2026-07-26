import re

from playwright.sync_api import Page, expect

from data.test_data import BASE_URL, TRAINER_ID


def test_open_trainer_page_from_main(authorized_page: Page):
    page = authorized_page

    page.locator('a[href="/trainers"]:visible').click()

    expect(page).to_have_url(f"{BASE_URL}/trainers")


def test_open_premium_from_trainer_page(authorized_page: Page):
    page = authorized_page

    page.locator('a[href="/trainers"]:visible').click()
    expect(page).to_have_url(f"{BASE_URL}/trainers")

    profile_link = page.get_by_role(
        "link",
        name=re.compile(rf"ID\s*{TRAINER_ID}")
    )

    expect(profile_link).to_be_visible()
    profile_link.click()

    expect(page).to_have_url(
        re.compile(rf".*/trainer/{TRAINER_ID}/?$")
    )