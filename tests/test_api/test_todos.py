import pytest

class TestTodos:
    @pytest.mark.api
    def test_get_todos(self,api_client):
        resp= api_client.session.get(f"{api_client.base_url}/todos")
        assert resp.status_code ==200

        data= resp.json()
        assert isinstance(data,list)
        assert len(data) >0