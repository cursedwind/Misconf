from misconf.core.http import HttpClient

class Engine:
    def __init__(self):
        self.client = HttpClient()

    def run(self, checks, url):
        results = []
        for check in checks:
            res = check(self.client, url)
            if res:
                results.append(res)
        return results
