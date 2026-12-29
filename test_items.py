from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_product_page_shows_add_to_basket_button(browser):
    browser.get("https://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/")
    locator = (By.CSS_SELECTOR, 'form#add_to_basket_form button[type="submit"]')
    WebDriverWait(browser, 10).until(EC.visibility_of_element_located(locator))
    assert len(browser.find_elements(*locator)) == 1, "Expected one visible add-to-basket button"
