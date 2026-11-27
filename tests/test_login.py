from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import config


def login(driver, username, password):
    driver.get(config.BASE_URL)
    wait = WebDriverWait(driver, config.TIMEOUT)
    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()
    return wait


def test_login_berhasil(driver):
    wait = login(driver, config.TEST_USER, config.TEST_PASS)
    title = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "title")))
    assert title.text == "Products"


def test_login_password_salah(driver):
    wait = login(driver, config.TEST_USER, "password_salah")
    error = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))
    )
    assert "do not match" in error.text
