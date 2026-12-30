from .base_page import BasePage
from .locators import LoginPageLocators


class LoginPage(BasePage):
    def should_be_login_page(self):
        assert '/login/' in self.browser.current_url, 'Login page URL is incorrect'
        assert self.is_element_present(LoginPageLocators.LOGIN_FORM), 'Login form is missing'
        assert self.is_element_present(LoginPageLocators.REGISTRATION_FORM), 'Registration form is missing'

    def register_new_user(self, email, password):
        self.visible_element(LoginPageLocators.EMAIL).send_keys(email)
        self.visible_element(LoginPageLocators.PASSWORD).send_keys(password)
        self.visible_element(LoginPageLocators.PASSWORD_CONFIRMATION).send_keys(password)
        self.click_element(LoginPageLocators.REGISTER_BUTTON)
