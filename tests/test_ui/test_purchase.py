"""UI 测试 —— 购物全流程（核心业务）"""

import pytest


class TestPurchaseFlow:

    @pytest.mark.ui
    @pytest.mark.smoke
    def test_add_to_cart_and_checkout(self, logged_in_page, cart_page, checkout_page, test_data):
        """完整的购物流程：加购 → 结账 → 确认"""
        ui = test_data["ui"]["saucedemo"]
        ip = logged_in_page

        # 1. 验证登录成功
        assert ip.get_title() == "Products"

        # 2. 添加商品
        ip.add_product_to_cart(ui["products"][0])
        ip.add_product_to_cart(ui["products"][1])
        assert ip.get_cart_count() == 2

        # 3. 进入购物车
        ip.go_to_cart()
        assert cart_page.get_title() == "Your Cart"
        assert cart_page.get_item_count() == 2

        # 4. 结账
        cart_page.checkout()
        assert checkout_page.get_title() == "Checkout: Your Information"

        # 5. 填写信息
        ck = ui["checkout"]
        checkout_page.fill_info(ck["first_name"], ck["last_name"], ck["postal_code"])
        assert checkout_page.get_title() == "Checkout: Overview"

        # 6. 确认订单
        checkout_page.finish()
        assert checkout_page.get_complete_text() == "Thank you for your order!"

    @pytest.mark.ui
    def test_empty_checkout_info(self, logged_in_page, cart_page, checkout_page):
        """空收货信息结账"""
        ip = logged_in_page

        # 加一个商品
        ip.add_product_to_cart("Sauce Labs Backpack")
        ip.go_to_cart()
        cart_page.checkout()

        # 不填信息直接继续
        checkout_page.continue_button.click()
        # 应显示错误
        error = checkout_page.page.locator('[data-test="error"]')
        assert error.is_visible()
