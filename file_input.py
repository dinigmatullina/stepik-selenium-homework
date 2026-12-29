from pathlib import Path
from tempfile import TemporaryDirectory

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def main():
    with TemporaryDirectory() as directory:
        attachment = Path(directory) / "bio.txt"
        attachment.touch()

        with webdriver.Chrome() as browser:
            browser.get("https://suninjuly.github.io/file_input.html")
            browser.find_element(By.NAME, "firstname").send_keys("Ivan")
            browser.find_element(By.NAME, "lastname").send_keys("Petrov")
            browser.find_element(By.NAME, "email").send_keys("ivan@example.com")
            browser.find_element(By.ID, "file").send_keys(str(attachment))
            browser.find_element(By.CSS_SELECTOR, 'button[type="submit"]').click()

            alert = WebDriverWait(browser, 5).until(EC.alert_is_present())
            print(alert.text)
            alert.accept()


if __name__ == "__main__":
    main()

