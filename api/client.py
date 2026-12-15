

import requests
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.util.retry import Retry


class JsonPlaceholderClient:
    BASE_URL = "https://jsonplaceholder.typicode.com"

    def __init__(self):
        self.session = requests.Session()
        # 配置重试策略，提升通过率
        retries = Retry(
            total=3,  # 总共重试3次
            backoff_factor=0.5,  # 重试间隔：0.5s, 1s, 2s...
            status_forcelist=[500, 502, 503, 504],  # 仅对服务器5xx错误重试
            allowed_methods=["GET"]  # 仅对GET请求重试（POST/DELETE不重试，避免重复创建/删除）
        )
        adapter = HTTPAdapter(max_retries=retries)
        self.session.mount("http://", adapter)

        self.session.headers.update({"Content-Type": "application/json"})

    def get(self, path: str, **kwargs) -> requests.Response:
        return self.session.get(f"{self.BASE_URL}{path}", timeout=30, **kwargs)

    def post(self, path: str, **kwargs) -> requests.Response:
        return self.session.post(f"{self.BASE_URL}{path}", timeout=10, **kwargs)

    def put(self, path: str, **kwargs) -> requests.Response:
        return self.session.put(f"{self.BASE_URL}{path}", timeout=10, **kwargs)

    def delete(self, path: str, **kwargs) -> requests.Response:
        return self.session.delete(f"{self.BASE_URL}{path}", timeout=10, **kwargs)

    def close(self):
        self.session.close()