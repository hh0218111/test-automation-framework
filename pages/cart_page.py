"""SauceDemo 购物车页 —— Page Object"""

from playwright.sync_api import Page


class CartPage:
    """购物车页面：查看商品和结账"""

    def __init__(self, page: Page):
        self.page = page
        self.title = page.locator(".title")
        self.checkout_button = page.locator('[data-test="checkout"]')
        self.cart_items = page.locator(".cart_item")
        self.continue_shopping = page.locator('[data-test="continue-shopping"]')

    def get_title(self):
        return self.title.inner_text()

    def get_item_count(self):
        """获取购物车商品数量"""
        return self.cart_items.count()

    def remove_item(self, product_name: str):
        """根据商品名删除"""
        item = self.page.locator(".cart_item", has_text=product_name)
        item.locator("button").click()

    def checkout(self):
        """点击结账"""
        self.checkout_button.click()
