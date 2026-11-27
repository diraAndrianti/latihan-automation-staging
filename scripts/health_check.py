"""Memastikan aplikasi uji dapat diakses sebelum test dijalankan."""
import os
import sys
import time

import requests
from dotenv import load_dotenv


def health_check(url, retries=5, delay=5, timeout=10):
    for attempt in range(1, retries + 1):
        try:
            response = requests.get(url, timeout=timeout)
            if response.status_code == 200:
                print(f"[OK] Aplikasi siap diuji (percobaan {attempt})")
                return True
            print(f"[GAGAL] Percobaan {attempt}: HTTP {response.status_code}")
        except requests.RequestException as error:
            # Hanya nama error yang dicetak agar URL rahasia tidak masuk log
            print(f"[GAGAL] Percobaan {attempt}: {type(error).__name__}")
        if attempt < retries:
            time.sleep(delay)
    return False


if __name__ == "__main__":
    load_dotenv()
    base_url = os.getenv("BASE_URL")
    if not base_url:
        sys.exit("[ERROR] BASE_URL belum diisi")
    if not health_check(base_url):
        sys.exit("[ERROR] Aplikasi tidak dapat diakses, test dibatalkan")
