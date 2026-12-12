class PlaywrightInventoryPage:
    ADD_TO_CART_BUTTONS = ".inventory_item button"
    CART_BADGE = ".shopping_cart_badge"
    X_LINK = '[data-test="social-x"]'

    def __init__(self, page):
        self.page = page

    def add_item_by_index(self, index):
        self.page.locator(self.ADD_TO_CART_BUTTONS).nth(index).click()

    def get_cart_badge_text(self):
        return self.page.locator(self.CART_BADGE).inner_text()

    def click_x_link(self):
        with self.page.context.expect_page(timeout=5000) as new_page_info:
            self.page.locator(self.X_LINK).click()

        return new_page_info.value
