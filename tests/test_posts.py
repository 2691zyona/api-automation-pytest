

class TestPosts:
    def test_get_single_post(self, api):
        r = api.get("/posts/1")
        assert r.status_code == 200
        body = r.json()
        assert body["id"] == 1
        assert body["userId"] == 1
        assert isinstance(body["title"], str) and body["title"]
        assert isinstance(body["body"], str) and body["body"]

    def test_get_post_not_found(self, api):
        r = api.get("/posts/999999")
        assert r.status_code == 404
        assert r.json() == {}

    def test_list_posts_with_limit(self, api):
        r = api.get("/posts", params={"_limit": 5})
        assert r.status_code == 200
        posts = r.json()
        assert len(posts) == 5
        assert all("id" in p and "title" in p for p in posts)

    def test_create_post(self, api):
        payload = {"title": "foo", "body": "bar", "userId": 1}
        r = api.post("/posts", json=payload)
        assert r.status_code == 201
        body = r.json()
        assert body["title"] == "foo"
        assert body["body"] == "bar"
        assert body["userId"] == 1
        assert body["id"] == 101  # jsonplaceholder 模拟 API，新 id 写死为 101

    def test_delete_post(self, api):
        r = api.delete("/posts/1")
        assert r.status_code == 200
        assert r.json() == {}