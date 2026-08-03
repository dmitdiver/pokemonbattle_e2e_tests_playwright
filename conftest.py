from http import HTTPStatus

import pytest
import requests

from playwright.sync_api import Page, expect

from data.test_data import (
    BASE_URL,
    EMAIL,
    PASSWORD,
    LAVKA_URL,
    TRAINER_TOKEN,
)

@pytest.fixture
def authorized_page(page: Page) -> Page:
    """Авторизация пользователя через UI."""

    page.goto(f"{BASE_URL}/login")

    email_input = page.locator("input").nth(0)
    password_input = page.locator("input").nth(1)

    email_input.fill(EMAIL)
    password_input.fill(PASSWORD)

    page.locator('button[type="submit"]').click()

    expect(page).not_to_have_url(
        f"{BASE_URL}/login",
        timeout=15_000,
    )

    return page

@pytest.fixture
def api_session():
    """Авторизованная HTTP-сессия для подготовки тестовых данных."""

    with requests.Session() as session:
        session.headers.update(
            {
                "trainer_token": TRAINER_TOKEN,
                "Content-Type": "application/json",
            }
        )

        yield session

def cancel_premium(api_session: requests.Session) -> None:
    """Отключает Premium, если он активен."""

    response = api_session.post(
        f"{LAVKA_URL}/cancel_premium"
    )

    assert response.status_code in {
        HTTPStatus.OK,
        HTTPStatus.BAD_REQUEST,
    }

    body = response.json()

    assert body["message"] in {
        "Пользователь потерял премиум",
        "Подписка уже отменена",
    }

def enable_premium(api_session: requests.Session) -> None:
    """Включает Premium через API."""

    response = api_session.post(
        f"{LAVKA_URL}/payments",
        json={
            "order_type": "premium",
            "details": {
                "card_number": "5555555544444442",
                "secure_code": "56456",
                "card_name": "IVAN IVANOV",
                "card_cvv": "125",
                "card_actual": "12/34",
                "avatar_id": 1,
                "days": 30,
            },
        },
    )

    assert response.status_code == HTTPStatus.OK

    body = response.json()

    assert body["message"] == "Транзакция успешна"
    assert body["days"] == 30

@pytest.fixture
def premium_disabled(api_session):
    """
    Перед тестом Premium отключён.
    После теста Premium также отключён.
    """

    cancel_premium(api_session)

    yield

    cancel_premium(api_session)

@pytest.fixture
def premium_enabled(api_session):
    """
    Перед тестом Premium включён.
    После теста Premium отключён.
    """

    cancel_premium(api_session)
    enable_premium(api_session)

    yield

    cancel_premium(api_session)