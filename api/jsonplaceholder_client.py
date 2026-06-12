"""JSONPlaceholder API 客户端 —— 封装所有API操作"""

import requests


class JSONPlaceholderClient:
    """对 JSONPlaceholder API 的统一封装"""

    def __init__(self):
        self.base_url = "https://jsonplaceholder.typicode.com"
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

    # ========== 用户 CRUD ==========

    def get_users(self):
        """获取所有用户"""
        return self.session.get(f"{self.base_url}/users")

    def get_user(self, user_id):
        """获取单个用户"""
        return self.session.get(f"{self.base_url}/users/{user_id}")

    def create_user(self, data):
        """创建用户"""
        return self.session.post(f"{self.base_url}/users", json=data)

    def update_user(self, user_id, data):
        """更新用户"""
        return self.session.put(f"{self.base_url}/users/{user_id}", json=data)

    def delete_user(self, user_id):
        """删除用户"""
        return self.session.delete(f"{self.base_url}/users/{user_id}")

    # ========== 文章 CRUD ==========

    def get_posts(self):
        """获取所有文章"""
        return self.session.get(f"{self.base_url}/posts")

    def get_post(self, post_id):
        """获取单篇文章"""
        return self.session.get(f"{self.base_url}/posts/{post_id}")

    def create_post(self, data):
        """创建文章"""
        return self.session.post(f"{self.base_url}/posts", json=data)

    # ========== 评论 ==========

    def get_comments(self, post_id=None):
        """获取评论，可选过滤文章ID"""
        if post_id:
            return self.session.get(f"{self.base_url}/comments", params={"postId": post_id})
        return self.session.get(f"{self.base_url}/comments")
