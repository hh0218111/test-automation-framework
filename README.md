# 测试自动化框架 (Test Automation Framework)

基于 pytest + requests + Playwright 的完整测试自动化项目，包含 API 接口测试和 UI 界面测试，支持 Page Object 设计模式、YAML 数据驱动、Allure 报告、失败自动截图和 GitHub Actions CI。

## 技术栈

| 类别 | 技术 |
|------|------|
| 测试框架 | pytest 9.x |
| API 测试 | requests + Session |
| UI 测试 | Playwright + Page Object Model |
| 数据驱动 | YAML |
| 测试报告 | Allure |
| CI/CD | GitHub Actions |
| 设计模式 | POM (Page Object Model) |

## 项目结构

```
test-automation-framework/
├── api/                          # API 客户端封装
│   └── jsonplaceholder_client.py # JSONPlaceholder API 封装类
├── pages/                        # UI 页面对象 (POM)
│   ├── login_page.py             # 登录页
│   ├── inventory_page.py         # 商品列表页
│   ├── cart_page.py              # 购物车页
│   └── checkout_page.py          # 结账页
├── tests/
│   ├── test_api/                 # 接口测试用例
│   │   ├── test_users.py         # 用户 CRUD (13 用例)
│   │   ├── test_posts.py         # 文章+评论 (5 用例)
│   │   ├── test_albums.py        # 相册 (2 用例)
│   │   └── test_todos.py         # 待办事项 (2 用例)
│   └── test_ui/                  # UI 测试用例
│       ├── test_login.py         # 登录测试 (4 用例)
│       ├── test_purchase.py      # 购物全流程 (2 用例)
│       └── test_login_practice.py # 扩展练习 (3 用例)
├── data/
│   └── test_data.yaml            # 测试数据（与代码分离）
├── conftest.py                    # 共享 Fixture + 失败截图 Hook
├── pytest.ini                     # pytest 配置 + Markers 定义
├── requirements.txt               # Python 依赖
└── .github/workflows/
    └── test.yml                   # GitHub Actions CI 配置
```

## 快速开始

### 安装依赖

```bash
pip install -r requirements.txt
python -m playwright install chromium
```

### 运行测试

```bash
# 运行所有测试
pytest -v

# 只运行 API 测试
pytest tests/test_api/ -v

# 只运行 UI 测试
pytest tests/test_ui/ -v

# 只运行冒烟测试
pytest -v -m smoke

# 生成 Allure 报告
pytest --alluredir=allure-results
allure serve allure-results
```

## 测试覆盖

| 类型 | 用例数 | 说明 |
|------|--------|------|
| API - 用户 CRUD | 8 条 | GET/POST/PUT/DELETE + 边界/异常 |
| API - 文章+评论 | 5 条 | GET/POST + 过滤参数 |
| API - 相册 | 2 条 | GET 列表 + 单条 |
| API - 待办 | 2 条 | GET 列表 + 单条 |
| UI - 登录 | 7 条 | 正常/错误密码/锁定/空值 |
| UI - 购物流程 | 2 条 | 加购→结账→确认 |
| UI - 扩展练习 | 3 条 | 删除商品/角标计数 |

## 设计亮点

- **数据驱动**：测试数据从 YAML 文件加载，与代码分离
- **POM 模式**：每个页面封装为独立类，测试用例只调用页面方法
- **失败自动截图**：conftest.py 的 hook 在测试失败时自动保存截图
- **CI 自动运行**：每次 push 自动触发 GitHub Actions 执行全量测试
- **Fixture 共享**：API 客户端、页面对象通过 fixture 统一管理，session 级别复用

## 待测试网站

- API: https://jsonplaceholder.typicode.com
- UI: https://www.saucedemo.com
