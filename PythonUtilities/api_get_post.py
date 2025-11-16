import sys
import json
import requests

def main():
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

    try:
        if method == "GET":
            resp = requests.get(url)
        elif method == "POST":
            resp = requests.post(url, json=body)
        else:
            print("Unsupported method. Use GET or POST.")
            sys.exit(1)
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
