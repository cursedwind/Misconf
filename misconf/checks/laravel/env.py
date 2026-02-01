import re
from misconf.core.result import make_result

def check_env_file_exposure(client, base_url):
    url = base_url.rstrip("/") + "/.env"
    response = client.request("GET", url)

    if not response or response["status"] != 200:
        return None

    patterns = [
        r"APP_KEY=",
        r"DB_PASSWORD=",
        r"MAIL_HOST=",
    ]

    for p in patterns:
        if re.search(p, response["text"], re.IGNORECASE):
            return make_result(
                name=".env File Exposed",
                severity="critical",
                evidence=f".env file accessible at {url}"
            )
    return None
