from math import log, sin

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from .locators import BasePageLocators


class BasePage:
    def __init__(self, browser, url):
        self.browser = browser
        self.url = url

    def open(self):
        self.browser.get(self.url)

    def visible_element(self, locator):
        return WebDriverWait(self.browser, 8).until(EC.visibility_of_element_located(locator))

    def click_element(self, locator):
        WebDriverWait(self.browser, 8).until(EC.element_to_be_clickable(locator)).click()

    def is_element_present(self, locator):
        return bool(self.browser.find_elements(*locator))

    def is_not_element_present(self, locator, timeout=4):
        try:
            WebDriverWait(self.browser, timeout).until(EC.presence_of_element_located(locator))
        except TimeoutException:
            return True
        return False

    def is_disappeared(self, locator, timeout=4):
        try:
            WebDriverWait(self.browser, timeout).until_not(EC.presence_of_element_located(locator))
        except TimeoutException:
            return False
        return True

    def go_to_login_page(self):
        from .login_page import LoginPage

        self.click_element(BasePageLocators.LOGIN_LINK)
        return LoginPage(self.browser, self.browser.current_url)

    def go_to_basket_page(self):
        from .basket_page import BasketPage

        self.click_element(BasePageLocators.BASKET_LINK)
        return BasketPage(self.browser, self.browser.current_url)

    def should_be_login_link(self):
        assert self.is_element_present(BasePageLocators.LOGIN_LINK), 'Login link is missing'

    def should_be_authorized_user(self):
        self.visible_element(BasePageLocators.USER_ICON)

    def answer_quiz(self):
        question = WebDriverWait(self.browser, 5).until(EC.alert_is_present())
        x = float(question.text.split()[2])
        question.send_keys(str(log(abs(12 * sin(x)))))
        question.accept()

    def solve_quiz_and_get_code(self):
        self.answer_quiz()
        result = WebDriverWait(self.browser, 5).until(EC.alert_is_present())
        code = result.text
        result.accept()
        return code
