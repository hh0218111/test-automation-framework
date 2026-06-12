"""SauceDemo 结账页 —— Page Object"""

from playwright.sync_api import Page


class CheckoutPage:
    """结账页面：填写信息和确认订单"""

    def __init__(self, page: Page):
        self.page = page
        self.title = page.locator(".title")
        self.first_name = page.locator('[data-test="firstName"]')
        self.last_name = page.locator('[data-test="lastName"]')
        self.postal_code = page.locator('[data-test="postalCode"]')
        self.continue_button = page.locator('[data-test="continue"]')
        self.finish_button = page.locator('[data-test="finish"]')
        self.complete_header = page.locator(".complete-header")
        self.total_label = page.locator(".summary_total_label")

    def get_title(self):
        return self.title.inner_text()

    def fill_info(self, first: str, last: str, zip_code: str):
        """填写收货信息"""
        self.first_name.fill(first)
        self.last_name.fill(last)
        self.postal_code.fill(zip_code)
        self.continue_button.click()

    def finish(self):
        """点击完成"""
        self.finish_button.click()

    def get_complete_text(self):
        """获取完成提示"""
        return self.complete_header.inner_text()

    def get_total(self):
        """获取总价"""
        return self.total_label.inner_text()
