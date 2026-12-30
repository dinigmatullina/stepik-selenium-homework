from pages.main_page import MainPage


MAIN_URL = 'https://selenium1py.pythonanywhere.com/'


def test_guest_can_go_to_login_page_from_main_page(browser):
    page = MainPage(browser, MAIN_URL)
    page.open()
    page.go_to_login_page().should_be_login_page()


def test_guest_should_see_login_link(browser):
    page = MainPage(browser, MAIN_URL)
    page.open()
    page.should_be_login_link()


def test_guest_cant_see_product_in_basket_opened_from_main_page(browser):
    page = MainPage(browser, MAIN_URL)
    page.open()
    page.go_to_basket_page().should_be_empty()
