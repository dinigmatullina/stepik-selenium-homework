from .base_page import BasePage
from .locators import BasketPageLocators


class BasketPage(BasePage):
    def should_be_empty(self):
        assert self.is_not_element_present(BasketPageLocators.ITEMS), 'Basket contains products'
        message = self.browser.find_element(*BasketPageLocators.CONTENT).text
        assert 'your basket is empty' in message.lower(), f'Missing empty basket message: {message!r}'
