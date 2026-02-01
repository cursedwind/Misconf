import re
from misconf.core.result import make_result

def check_laravel_debug_mode(client, base_url):
    response = client.request("GET", base_url)
    if not response or response["status"] != 200:
        return None

    patterns = [
        r"APP_DEBUG=true",
        r"Whoops, looks like something went wrong",
        r"Stack trace",
    ]

    for p in patterns:
        if re.search(p, response["text"], re.IGNORECASE):
            return make_result(
                name="Laravel Debug Mode Enabled",
                severity="high",
                evidence=f"Debug info exposed at {base_url}"
            )
    return None
