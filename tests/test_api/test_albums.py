""" API 测试 -- 相册"""

import pytest

class TestAlbums:

    #1.标记：APi测试用例：获取所有相册和获取单个相册
    @pytest.mark.api
    #2.函数：测试获取所有相册
    def test_get_all_albums(self, api_client):
        """获取所有相册"""
        
        #3.发请求：用session.get()方法发请求，获取所有相册
        resp = api_client.session.get(f"{api_client.base_url}/albums")

        #4.断言：状态码是200，响应体是一个列表，列表长度大于0
        assert resp.status_code == 200

        #5.把响应体转换成json格式，断言它是一个列表，列表长度大于0
        albums = resp.json()
        #6.断言：响应体是一个列表
        assert isinstance(albums,list)
        #7.断言：列表不能为空
        assert len(albums) > 0

    #2.函数：测试获取单个相册
    @pytest.mark.api
    def test_get_single_album(self, api_client):
        """获取单个相册"""
        #3.发请求：用session.get()方法发请求，获取单个相册
        resp =  api_client.session.get(f"{api_client.base_url}/albums/1")
        #4.断言：状态码是200，响应体包含正确的ID
        assert resp.status_code == 200
        #5.把响应体转换成json格式，断言它包含正确的ID
        assert resp.json()["id"] ==1