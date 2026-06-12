import pytest

class TestLoginPractice:
    @pytest.mark.ui
    def test_wrong_username(self,login_page):
        """ 错误用户名登录"""
        #打开+登录(用错误用户名)
        login_page.goto()
        login_page.login("wrong_username", "secret_sauce")

        #获取错误提示文本
        error = login_page.get_error_text()
        #断言错误提示文本包含预期内容
        assert "do not match" in error

# 练习1：从购物车删除商品
    @pytest.mark.ui
    def test_remove_item(self,logged_in_page,cart_page):
        """加商品-进购物车 - 删除商品 - 验证没了"""
        ip = logged_in_page

        #操作
        ip.add_product_to_cart("Sauce Labs Backpack")
        ip.go_to_cart()
        cart_page.remove_item("Sauce Labs Backpack")

        #断言
        assert cart_page.get_item_count()==0
# 练习2：加商品验证购物车徽标
    @pytest.mark.api
    def test_cart_badge(self,logged_in_page):
        """ 加一个商品，购物车角标变成1"""
        ip=logged_in_page

        #操作
        ip.add_product_to_cart("Sauce Labs Onesie")

        #断言
        assert ip.get_cart_count()==1