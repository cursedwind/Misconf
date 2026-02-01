import requests

class HttpClient:
    def __init__(self, timeout=10, verify=True, proxy=None):
        self.timeout = timeout
        self.session = requests.Session()
        self.session.verify = verify
        if proxy:
            self.session.proxies.update(proxy)

    def request(self, method, url, **kwargs):
        try:
            r = self.session.request(
                method,
                url,
                timeout=self.timeout,
                allow_redirects=True,
                **kwargs
            )
            return {
                "url": url,
                "status": r.status_code,
                "headers": r.headers,
                "text": r.text,
                "json": self._safe_json(r),
            }
        except requests.RequestException:
            return None

    def _safe_json(self, response):
        try:
            return response.json()
        except ValueError:
            return None