"""Sample test to show the pattern. Add the remaining required scenarios.

Required (>=6 total): valid login, wrong password error, empty username error,
add 1 -> badge 1, add 2 -> badge 2, open cart -> correct items listed.
"""
from pages.products_page import ProductsPage


def test_valid_login(login_page):
    login_page.login("standard_user", "secret_sauce")
    assert ProductsPage(login_page.page).is_loaded()

# TODO: add the other 5 scenarios.
