"""API 测试 —— 用户 CRUD（JSONPlaceholder）"""

import pytest


class TestGetUsers:

    @pytest.mark.api
    def test_get_all_users(self, api_client):
        """获取所有用户列表"""
        resp = api_client.get_users()
        assert resp.status_code == 200
        users = resp.json()
        assert isinstance(users, list)
        assert len(users) > 0
        # 每个用户至少有 id、name、email
        for user in users:
            assert "id" in user
            assert "name" in user

    @pytest.mark.api
    def test_get_single_user(self, api_client):
        """获取单个用户"""
        resp = api_client.get_user(1)
        assert resp.status_code == 200
        data = resp.json()
        assert data["id"] == 1
        assert "name" in data

    @pytest.mark.api
    def test_get_user_not_found(self, api_client):
        """获取不存在的用户"""
        resp = api_client.get_user(99999)
        assert resp.status_code == 404


class TestCreateUser:

    @pytest.mark.api
    @pytest.mark.smoke
    def test_create_user(self, api_client, test_data):
        """创建用户"""
        user_data = test_data["users"]["create"]
        resp = api_client.create_user(user_data)
        assert resp.status_code == 201
        data = resp.json()
        assert data["name"] == user_data["name"]
        assert "id" in data  # JSONPlaceholder 会返回 id=11

    @pytest.mark.api
    def test_create_user_empty_body(self, api_client):
        """空请求体创建用户"""
        resp = api_client.create_user({})
        assert resp.status_code == 201
        assert "id" in resp.json()


class TestUpdateUser:

    @pytest.mark.api
    def test_update_user(self, api_client, test_data):
        """更新用户"""
        update_data = test_data["users"]["update"]
        resp = api_client.update_user(1, update_data)
        assert resp.status_code == 200
        data = resp.json()
        assert data["name"] == update_data["name"]

    @pytest.mark.api
    def test_update_user_partial(self, api_client):
        """部分更新用户"""
        resp = api_client.update_user(1, {"name": "只改名"})
        assert resp.status_code == 200
        assert resp.json()["name"] == "只改名"


class TestDeleteUser:

    @pytest.mark.api
    @pytest.mark.smoke
    def test_delete_user(self, api_client):
        """删除用户"""
        resp = api_client.delete_user(1)
        assert resp.status_code == 200
