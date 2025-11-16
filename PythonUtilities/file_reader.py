import sys
from pathlib import Path

def main():
    if len(sys.argv) < 2:
        print("Usage: python file_reader.py <path-to-text-file>")
        sys.exit(1)

    path = Path(sys.argv[1])
    if not path.exists():
        print("File not found:", path)
        sys.exit(1)

    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        print("File is not valid UTF-8 text.")
        sys.exit(1)

    print(text)

if __name__ == "__main__":
    main()
