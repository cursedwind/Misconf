from misconf.core.result import make_result

def check_cors_misconfiguration(client, base_url):
    response = client.request("GET", base_url)
    if not response or response["status"] != 200:
        return None

    headers = response["headers"]
    acao = headers.get("Access-Control-Allow-Origin")
    acc = headers.get("Access-Control-Allow-Credentials")

    if acao == "*" and acc and acc.lower() == "true":
        return make_result(
            name="CORS Misconfiguration",
            severity="high",
            evidence=f"CORS allows * with credentials at {base_url}"
        )
    return None
