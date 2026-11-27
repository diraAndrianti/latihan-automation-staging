# Latihan Automation Testing + Staging

## 1. Deskripsi Proyek
Automation test fitur login dengan Selenium + PyTest, dijalankan otomatis lewat GitHub Actions.
Sebagai simulasi staging digunakan situs latihan publik SauceDemo.

## 2. Struktur Proyek
- `.github/workflows/automation-test.yml` : pipeline CI
- `scripts/health_check.py` : cek aplikasi sebelum test
- `tests/` : fixture browser dan test case
- `config.py` : membaca variabel environment

## 3. Variabel Environment
| Variabel | Fungsi |
|---|---|
| BASE_URL | Alamat aplikasi uji |
| TEST_USER | Username akun test |
| TEST_PASS | Password akun test |
| BROWSER | Browser (saat ini: chrome) |
| HEADLESS | true / false |
| TIMEOUT | Batas tunggu elemen (detik) |

## 4. Langkah Instalasi

### Prasyarat
Python 3.10+, Git, dan Google Chrome. Driver diurus otomatis oleh Selenium Manager.

### Setup virtual environment
```bash
git clone <URL-REPO>
cd latihan-automation-staging
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux/macOS
```

### Instalasi dependensi
```bash
pip install -r requirements.txt
cp .env.example .env         # Windows (cmd): copy .env.example .env
```
Isi nilai di file `.env`.

### Cara menjalankan test
```bash
python scripts/health_check.py
pytest -v
```

## 5. Pipeline CI
Buat environment `staging`, lalu isi secrets `BASE_URL`, `TEST_USER`, `TEST_PASS`.
Pipeline berjalan saat push dan pull request ke `main`.

## 6. Troubleshooting
| Masalah | Solusi |
|---|---|
| `ModuleNotFoundError: No module named 'selenium'` | Aktifkan venv, lalu `pip install -r requirements.txt` |
| `SessionNotCreatedException` | Perbarui Chrome dan Selenium; hapus chromedriver lama dari PATH |
