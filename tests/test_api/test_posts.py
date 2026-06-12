"""API 测试 —— 文章和评论"""

import pytest


class TestPosts:

    @pytest.mark.api
    def test_get_all_posts(self, api_client):
        """获取所有文章"""
        resp = api_client.get_posts()
        assert resp.status_code == 200
        posts = resp.json()
        assert len(posts) > 0
        assert "title" in posts[0]

    @pytest.mark.api
    def test_get_single_post(self, api_client):
        """获取单篇文章"""
        resp = api_client.get_post(1)
        assert resp.status_code == 200
        assert resp.json()["id"] == 1

    @pytest.mark.api
    @pytest.mark.smoke
    def test_create_post(self, api_client):
        """创建文章"""
        data = {"title": "测试文章", "body": "这是内容", "userId": 1}
        resp = api_client.create_post(data)
        assert resp.status_code == 201
        assert resp.json()["title"] == data["title"]


class TestComments:

    @pytest.mark.api
    def test_get_all_comments(self, api_client):
        """获取所有评论"""
        resp = api_client.get_comments()
        assert resp.status_code == 200
        comments = resp.json()
        assert len(comments) > 0

    @pytest.mark.api
    def test_get_comments_for_post(self, api_client):
        """获取指定文章的评论"""
        resp = api_client.get_comments(post_id=1)
        assert resp.status_code == 200
        comments = resp.json()
        for c in comments:
            assert c["postId"] == 1
