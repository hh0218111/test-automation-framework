"""SauceDemo 商品列表页 —— Page Object"""

from playwright.sync_api import Page


class InventoryPage:
    """商品列表页：浏览和添加商品"""

    def __init__(self, page: Page):
        self.page = page
        self.title = page.locator(".title")
        self.sort_select = page.locator('[data-test="product-sort-container"]')
        self.cart_icon = page.locator(".shopping_cart_link")
        self.cart_badge = page.locator(".shopping_cart_badge")

    def get_title(self):
        """获取页面标题"""
        return self.title.inner_text()

    def add_product_to_cart(self, product_name: str):
        """根据商品名添加到购物车"""
        # 找到包含商品名的卡片，点其中的 Add to cart 按钮
        card = self.page.locator(".inventory_item", has_text=product_name)
        card.locator("button").click()

    def get_cart_count(self):
        """获取购物车数量"""
        return int(self.cart_badge.inner_text())

    def go_to_cart(self):
        """进入购物车"""
        self.cart_icon.click()
