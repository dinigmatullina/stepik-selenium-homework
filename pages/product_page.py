from .base_page import BasePage
from .locators import ProductPageLocators


class ProductPage(BasePage):
    def get_product_details(self):
        title = self.visible_element(ProductPageLocators.TITLE).text
        price = self.visible_element(ProductPageLocators.PRICE).text
        return title, price

    def add_to_basket(self):
        self.click_element(ProductPageLocators.ADD_TO_BASKET)

    def should_show_added_product(self, title):
        displayed_title = self.visible_element(ProductPageLocators.ADDED_TITLE).text
        assert displayed_title == title, f'Expected added product {title!r}, got {displayed_title!r}'

    def should_show_basket_total(self, price):
        displayed_price = self.visible_element(ProductPageLocators.BASKET_TOTAL).text
        assert displayed_price == price, f'Expected basket total {price!r}, got {displayed_price!r}'

    def should_not_show_success_message(self):
        assert self.is_not_element_present(ProductPageLocators.SUCCESS), 'Unexpected success message'

    def should_hide_success_message(self):
        assert self.is_disappeared(ProductPageLocators.SUCCESS), 'Success message did not disappear'
