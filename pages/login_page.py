"""SauceDemo 登录页面 —— Page Object"""

from playwright.sync_api import Page


class LoginPage:
    """登录页面：封装定位器和操作"""

    def __init__(self, page: Page):
        self.page = page
        # 定位器
        self.username_input = page.locator('[data-test="username"]')
        self.password_input = page.locator('[data-test="password"]')
        self.login_button = page.locator('[data-test="login-button"]')
        self.error_msg = page.locator('[data-test="error"]')

    def goto(self):
        """打开登录页"""
        self.page.goto("https://www.saucedemo.com")

    def login(self, username: str, password: str):
        """执行登录"""
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def get_error_text(self):
        """获取错误提示文字"""
        return self.error_msg.inner_text()
