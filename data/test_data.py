import os

from dotenv import load_dotenv


load_dotenv()


BASE_URL = os.getenv(
    "BASE_URL",
    "https://pokemonbattle.ru",
)

PREMIUM_URL = f"{BASE_URL}/premium"

LAVKA_URL = os.getenv(
    "LAVKA_URL",
    "https://lavka.pokemonbattle.ru",
)

EMAIL = os.getenv("EMAIL", "")
PASSWORD = os.getenv("PASSWORD", "")

TRAINER_TOKEN = os.getenv("TRAINER_TOKEN", "")
TRAINER_ID = os.getenv("TRAINER_ID", "")

ACHIEVEMENT_NAME = os.getenv(
    "ACHIEVEMENT_NAME",
    "Начало большого пути",
)

CARD_NUMBER = os.getenv(
    "CARD_NUMBER",
    "5555555544444442",
)

THREE_DS_CODE = os.getenv(
    "THREE_DS_CODE",
    "56456",
)

CARD_NAME = os.getenv(
    "CARD_NAME",
    "IVAN IVANOV",
)

CARD_CVV = os.getenv(
    "CARD_CVV",
    "125",
)

CARD_ACTUAL = os.getenv(
    "CARD_ACTUAL",
    "12/34",
)

PREMIUM_DAYS = int(
    os.getenv("PREMIUM_DAYS", "30")
)

AVATAR_ID = int(
    os.getenv("AVATAR_ID", "1")
)

SCREENSHOT_CARD_NUMBER = os.getenv(
    "SCREENSHOT_CARD_NUMBER",
    "4111111111111111",
)

INVALID_CARD_NUMBER = os.getenv(
    "INVALID_CARD_NUMBER",
    "0000000000000000",
)

INVALID_CARD_ACTUAL = os.getenv(
    "INVALID_CARD_ACTUAL",
    "11/11",
)