"""ProductsPage — Page Object for the SauceDemo inventory page."""


class ProductsPage:
    def __init__(self, page):
        self.page = page

    def is_loaded(self):
        return self.page.get_by_text("Products").is_visible()

    def add_to_cart(self, product_name):
        self.page.get_by_text(product_name).click()
        self.page.get_by_role("button", name="Add to cart").click()
        self.page.go_back()

    def cart_count(self):
        badge = self.page.locator(".shopping_cart_badge")
        if badge.count() == 0:
            return 0
        return int(badge.inner_text())
