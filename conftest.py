"""共享 fixture —— 所有测试共用"""

import pytest
import yaml
import os
from api.jsonplaceholder_client import JSONPlaceholderClient
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


# ========== 路径工具 ==========

def get_project_root():
    """获取项目根目录"""
    return os.path.dirname(os.path.abspath(__file__))


def load_yaml(filename: str):
    """从 data 目录加载 YAML 文件"""
    filepath = os.path.join(get_project_root(), "data", filename)
    with open(filepath, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


# ========== API Fixture ==========

@pytest.fixture(scope="session")
def api_client():
    """API客户端 —— 整个测试会话复用"""
    client = JSONPlaceholderClient()    # 创建客户端
    yield client                        # 交给测试用
    client.session.close()              # 测试会话结束后关闭session S


@pytest.fixture(scope="session")
def test_data():
    """加载测试数据"""
    return load_yaml("test_data.yaml")


# ========== UI Fixture ==========

@pytest.fixture
def login_page(page):
    """登录页面对象"""
    lp = LoginPage(page)
    return lp


@pytest.fixture
def inventory_page(page):
    """商品列表页对象"""
    return InventoryPage(page)


@pytest.fixture
def cart_page(page):
    """购物车页对象"""
    return CartPage(page)


@pytest.fixture
def checkout_page(page):
    """结账页对象"""
    return CheckoutPage(page)


@pytest.fixture
def logged_in_page(login_page, test_data):
    """已登录的商品页 —— 预登录状态"""
    ui_data = test_data["ui"]["saucedemo"]
    login_page.goto()
    login_page.login(ui_data["username"], ui_data["password"])
    ip = InventoryPage(login_page.page)
    return ip


# ========== 失败截图 Hook ==========

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        # UI测试失败时自动截图
        page = item.funcargs.get("page", None)
        if page:
            screenshot_dir = os.path.join(get_project_root(), "screenshots")
            os.makedirs(screenshot_dir, exist_ok=True)
            screenshot_path = os.path.join(screenshot_dir, f"{item.name}.png")
            page.screenshot(path=screenshot_path)
