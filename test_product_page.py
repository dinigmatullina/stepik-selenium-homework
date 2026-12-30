from uuid import uuid4

import pytest

from pages.login_page import LoginPage
from pages.product_page import ProductPage


PRODUCT_URL = 'https://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/'
LOGIN_URL = 'https://selenium1py.pythonanywhere.com/accounts/login/'


def open_product(browser):
    page = ProductPage(browser, PRODUCT_URL)
    page.open()
    return page


def add_and_check_product(page):
    title, price = page.get_product_details()
    page.add_to_basket()
    page.should_show_added_product(title)
    page.should_show_basket_total(price)


@pytest.mark.need_review
def test_guest_can_add_product_to_basket(browser):
    add_and_check_product(open_product(browser))


@pytest.mark.need_review
def test_guest_can_go_to_login_page_from_product_page(browser):
    open_product(browser).go_to_login_page().should_be_login_page()


@pytest.mark.need_review
def test_guest_cant_see_product_in_basket_opened_from_product_page(browser):
    open_product(browser).go_to_basket_page().should_be_empty()


def test_guest_should_see_login_link_on_product_page(browser):
    open_product(browser).should_be_login_link()


def test_guest_cant_see_success_message(browser):
    open_product(browser).should_not_show_success_message()


@pytest.mark.xfail(reason='Adding a product displays a success message', strict=True)
def test_guest_cant_see_success_message_after_adding_product_to_basket(browser):
    page = open_product(browser)
    page.add_to_basket()
    page.should_not_show_success_message()


@pytest.mark.xfail(reason='The success message remains on the page', strict=True)
def test_message_disappeared_after_adding_product_to_basket(browser):
    page = open_product(browser)
    page.add_to_basket()
    page.should_hide_success_message()


class TestUserAddToBasketFromProductPage:
    @pytest.fixture(autouse=True)
    def setup(self, browser):
        login = LoginPage(browser, LOGIN_URL)
        login.open()
        login.register_new_user(f'test-{uuid4().hex}@example.com', f'Qa!{uuid4().hex}')
        login.should_be_authorized_user()

    @pytest.mark.need_review
    def test_user_can_add_product_to_basket(self, browser):
        add_and_check_product(open_product(browser))

    def test_user_cant_see_success_message(self, browser):
        open_product(browser).should_not_show_success_message()
