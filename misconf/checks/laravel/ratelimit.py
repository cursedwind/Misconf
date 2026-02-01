from misconf.core.result import make_result

def check_ratelimit_misconfiguration(client, base_url):
    response = client.request("GET", base_url)
    if not response:
        return None

    if response["status"] == 429:
        return None  

    headers = response["headers"]
    rate_headers = [
        "X-RateLimit-Limit",
        "X-RateLimit-Remaining",
        "Retry-After",
    ]

    for h in rate_headers:
        if h in headers:
            return None  

    return make_result(
        name="Rate Limit Misconfiguration",
        severity="medium",
        evidence=f"No rate limiting headers at {base_url}"
    )
