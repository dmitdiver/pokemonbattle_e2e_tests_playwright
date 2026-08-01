from playwright.sync_api import Page
from data.test_data import BASE_URL
from pages.base_page import BasePage


class LoginPage(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)

    def open(self):
        super().open(BASE_URL)
