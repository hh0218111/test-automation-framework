"""UI 测试 —— 登录"""

import pytest


class TestLogin:

    @pytest.mark.ui
    @pytest.mark.smoke
    def test_login_success(self, login_page, test_data):
        """正常登录"""
        ui = test_data["ui"]["saucedemo"]
        login_page.goto()
        login_page.login(ui["username"], ui["password"])
        # 登录成功应跳转到 inventory.html
        assert "inventory.html" in login_page.page.url

    @pytest.mark.ui
    def test_login_wrong_password(self, login_page):
        """错误密码登录"""
        login_page.goto()
        login_page.login("standard_user", "wrong_password")
        error = login_page.get_error_text()
        assert "Username and password do not match" in error

    @pytest.mark.ui
    def test_login_locked_user(self, login_page):
        """锁定用户登录"""
        login_page.goto()
        login_page.login("locked_out_user", "secret_sauce")
        error = login_page.get_error_text()
        assert "locked out" in error.lower()

    @pytest.mark.ui
    def test_login_empty_fields(self, login_page):
        """空字段登录"""
        login_page.goto()
        login_page.login("", "")
        error = login_page.get_error_text()
        assert "Username is required" in error


