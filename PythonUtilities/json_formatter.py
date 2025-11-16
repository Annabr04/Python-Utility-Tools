import json
import sys

def format_json_str(s: str) -> str:
    obj = json.loads(s)
    return json.dumps(obj, indent=4, sort_keys=True)

def main():
    if len(sys.argv) < 2:
        print("Usage: python json_formatter.py <file.json or raw-json-string>")
        sys.exit(1)

    arg = sys.argv[1]
    try:
        # Try to treat argument as a filename
        with open(arg, "r", encoding="utf-8") as f:
            content = f.read()
        print(format_json_str(content))
    except FileNotFoundError:
        # Treat as raw JSON
        try:
            print(format_json_str(arg))
        except json.JSONDecodeError as e:
            print("Invalid JSON input:", e)

if __name__ == "__main__":
    main()
