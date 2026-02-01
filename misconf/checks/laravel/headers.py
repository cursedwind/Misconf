from misconf.core.result import make_result

def check_laravel_security_headers(client, base_url):
    response = client.request("GET", base_url)
    if not response or response["status"] != 200:
        return None

    headers = response["headers"]
    required_headers = [
        "X-Frame-Options",
        "X-Content-Type-Options",
        "Referrer-Policy",
        "Content-Security-Policy",
    ]

    missing = [h for h in required_headers if h not in headers]

    if missing:
        return make_result(
            name="Missing Security Headers",
            severity="medium",
            evidence=f"Missing headers: {', '.join(missing)} at {base_url}"
        )
    return None
