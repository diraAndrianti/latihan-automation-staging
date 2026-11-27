import os

from dotenv import load_dotenv

# Membaca file .env jika ada. Variabel yang sudah diset sistem/CI tidak ditimpa.
load_dotenv()


def get_required(name):
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Variabel environment {name} belum diisi")
    return value


BASE_URL = get_required("BASE_URL")
TEST_USER = get_required("TEST_USER")
TEST_PASS = get_required("TEST_PASS")
BROWSER = os.getenv("BROWSER", "chrome").lower()
HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"
TIMEOUT = int(os.getenv("TIMEOUT", "10"))
