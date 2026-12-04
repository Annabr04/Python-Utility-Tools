import json
import sys

import requests

# Fail hung requests instead of blocking indefinitely.
DEFAULT_TIMEOUT = 10


def send_request(method: str, url: str, body=None, timeout: float = DEFAULT_TIMEOUT):
    """Send a GET or POST and return the response. timeout is required."""
    if method == "GET":
        return requests.get(url, timeout=timeout)
    if method == "POST":
        return requests.post(url, json=body, timeout=timeout)
    raise ValueError("Unsupported method. Use GET or POST.")


def main() -> None:
    if len(sys.argv) < 3:
        print("Usage: python api_get_post.py <GET|POST> <url> [json-body]")
        sys.exit(1)

    method = sys.argv[1].upper()
    url = sys.argv[2]
    body = None

    if method == "POST":
        if len(sys.argv) < 4:
            print("POST requires a JSON body argument.")
            sys.exit(1)
        try:
            body = json.loads(sys.argv[3])
        except json.JSONDecodeError as e:
            print("Invalid JSON body:", e)
            sys.exit(1)

    if method not in {"GET", "POST"}:
        print("Unsupported method. Use GET or POST.")
        sys.exit(1)

    try:
        resp = send_request(method, url, body=body, timeout=DEFAULT_TIMEOUT)
    except requests.RequestException as e:
        print("Request failed:", e)
        sys.exit(1)

    print("Status:", resp.status_code)
    try:
        data = resp.json()
        print("JSON response:")
        print(json.dumps(data, indent=4))
    except ValueError:
        print("Raw response:")
        print(resp.text)


if __name__ == "__main__":
    main()
